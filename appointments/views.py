from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import BarberProfile, CustomerProfile, User
from accounts.roles import role_required

from .forms import BarberScheduleForm, BookingConfirmForm, BookingSearchForm
from .models import Appointment, BarberSchedule
from .services import create_booking, get_available_slots


def _customer_profile(user):
    """Return the customer's profile, creating it for older accounts."""

    profile, _ = CustomerProfile.objects.get_or_create(user=user)
    return profile


def _barber_profile(user):
    """Return the barber's profile, creating it if it was never made."""

    profile, _ = BarberProfile.objects.get_or_create(user=user)
    return profile


# ---------------------------------------------------------------------------
# Customer views
# ---------------------------------------------------------------------------


@role_required(User.Role.CUSTOMER)
def book_appointment(request):
    """Pick location, service, barber and date, then a free slot."""

    if request.method == "POST":
        form = BookingConfirmForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            try:
                appointment = create_booking(
                    customer=_customer_profile(request.user),
                    barber=data["barber"],
                    location=data["location"],
                    service=data["service"],
                    booking_date=data["date"],
                    start_time=data["start_time"],
                    customer_notes=data["customer_notes"],
                )
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
            else:
                messages.success(
                    request,
                    "Booking request sent. Your barber will approve or "
                    "reject it, and you can follow its status here.",
                )
                return redirect("my_appointments")
        else:
            messages.error(request, "Please choose a time slot and try again.")
        search_form = BookingSearchForm(request.POST)
    else:
        search_form = BookingSearchForm(request.GET or None)

    slots = None
    if search_form.is_bound and search_form.is_valid():
        data = search_form.cleaned_data
        slots = get_available_slots(
            data["barber"], data["location"], data["service"], data["date"]
        )

    return render(
        request,
        "appointments/book.html",
        {
            "form": search_form,
            "slots": slots,
            "notes_form": BookingConfirmForm(),
        },
    )


@role_required(User.Role.CUSTOMER)
def my_appointments(request):
    """List the logged in customer's own appointments (FR-104)."""

    appointments = (
        Appointment.objects.filter(customer__user=request.user)
        .select_related("barber__user", "service", "location")
        .order_by("-appointment_date", "-start_time")
    )
    today = timezone.localdate()
    return render(
        request,
        "appointments/my_appointments.html",
        {
            "upcoming": [a for a in appointments if a.appointment_date >= today],
            "past": [a for a in appointments if a.appointment_date < today],
        },
    )


@require_POST
@role_required(User.Role.CUSTOMER)
def cancel_appointment(request, pk):
    """Cancel one of the customer's own open appointments."""

    appointment = get_object_or_404(Appointment, pk=pk, customer__user=request.user)
    if appointment.can_cancel:
        appointment.status = Appointment.Status.CANCELLED
        appointment.save(update_fields=["status", "updated_at"])
        messages.success(request, "Your appointment has been cancelled.")
    else:
        messages.error(request, "This appointment can no longer be cancelled.")
    return redirect("my_appointments")


# ---------------------------------------------------------------------------
# Barber views
# ---------------------------------------------------------------------------


@require_POST
@role_required(User.Role.BARBER)
def barber_update_appointment(request, pk, action):
    """Approve, reject or complete one of the barber's own appointments."""

    appointment = get_object_or_404(Appointment, pk=pk, barber__user=request.user)
    try:
        appointment.apply_barber_action(action)
    except ValidationError as error:
        messages.error(request, " ".join(error.messages))
    else:
        messages.success(
            request, f"Appointment marked {appointment.get_status_display().lower()}."
        )
    return redirect("barber_dashboard")


@role_required(User.Role.BARBER)
def barber_schedule(request):
    """List the barber's working days and add a new one."""

    barber = _barber_profile(request.user)
    form = BarberScheduleForm(request.POST or None, barber=barber)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Schedule saved.")
        return redirect("barber_schedule")

    return render(
        request,
        "appointments/barber_schedule.html",
        {
            "form": form,
            "schedules": barber.schedules.select_related("location"),
        },
    )


@role_required(User.Role.BARBER)
def barber_schedule_edit(request, pk):
    """Edit one of the barber's own schedule entries."""

    barber = _barber_profile(request.user)
    schedule = get_object_or_404(BarberSchedule, pk=pk, barber=barber)
    form = BarberScheduleForm(request.POST or None, instance=schedule, barber=barber)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Schedule updated.")
        return redirect("barber_schedule")
    return render(
        request,
        "appointments/barber_schedule_edit.html",
        {"form": form, "schedule": schedule},
    )


@require_POST
@role_required(User.Role.BARBER)
def barber_schedule_delete(request, pk):
    """Remove one of the barber's own schedule entries."""

    schedule = get_object_or_404(
        BarberSchedule, pk=pk, barber=_barber_profile(request.user)
    )
    schedule.delete()
    messages.success(request, "Schedule removed.")
    return redirect("barber_schedule")


# ---------------------------------------------------------------------------
# Owner views
# ---------------------------------------------------------------------------


@role_required(User.Role.OWNER)
def owner_appointments(request):
    """All appointments across every barber and location."""

    appointments = Appointment.objects.select_related(
        "customer__user", "barber__user", "service", "location"
    ).order_by("-appointment_date", "-start_time")

    status = request.GET.get("status", "")
    if status in Appointment.Status.values:
        appointments = appointments.filter(status=status)

    return render(
        request,
        "appointments/owner_appointments.html",
        {
            "appointments": appointments,
            "statuses": Appointment.Status.choices,
            "current_status": status,
        },
    )
