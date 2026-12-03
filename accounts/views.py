from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from appointments.models import Appointment
from locations.models import StoreLocation
from services.models import Service

from .forms import (
    BarberAccountForm,
    BarberEditForm,
    CustomerProfileForm,
    CustomerRegistrationForm,
)
from .models import BarberProfile, CustomerProfile, User
from .roles import role_required


def register_customer(request):
    """Register a new customer account and its profile together."""

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            # The user and profile are saved together or not at all, so
            # the phone number is never lost.
            with transaction.atomic():
                user = form.save()
                CustomerProfile.objects.create(
                    user=user,
                    phone_number=form.cleaned_data["phone_number"],
                )

            login(request, user)
            messages.success(request, "Welcome to SoSo The Barber!")
            return redirect("dashboard")
    else:
        form = CustomerRegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    """Send the authenticated user to the correct dashboard."""

    if request.user.role == User.Role.CUSTOMER:
        return redirect("customer_dashboard")
    if request.user.role == User.Role.BARBER:
        return redirect("barber_dashboard")
    if request.user.role == User.Role.OWNER:
        return redirect("owner_dashboard")
    return redirect("home")


@role_required(User.Role.CUSTOMER)
def customer_dashboard(request):
    """Customer home: next appointments and quick links."""

    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    upcoming = (
        Appointment.objects.filter(
            customer=profile,
            appointment_date__gte=timezone.localdate(),
            status__in=Appointment.OPEN_STATUSES,
        )
        .select_related("barber__user", "service", "location")
        .order_by("appointment_date", "start_time")[:5]
    )
    return render(
        request,
        "accounts/customer_dashboard.html",
        {"profile": profile, "upcoming": upcoming},
    )


@role_required(User.Role.CUSTOMER)
def customer_profile(request):
    """Let the customer view and update their own details (FR-06)."""

    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    form = CustomerProfileForm(
        request.POST or None, instance=request.user, profile=profile
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("customer_profile")
    return render(request, "accounts/customer_profile.html", {"form": form})


@role_required(User.Role.BARBER)
def barber_dashboard(request):
    """Barber home: pending requests and upcoming approved work."""

    barber, _ = BarberProfile.objects.get_or_create(user=request.user)
    mine = Appointment.objects.filter(barber=barber).select_related(
        "customer__user", "service", "location"
    )
    today = timezone.localdate()
    return render(
        request,
        "accounts/barber_dashboard.html",
        {
            "pending": mine.filter(
                status=Appointment.Status.PENDING, appointment_date__gte=today
            ),
            "upcoming": mine.filter(
                status=Appointment.Status.APPROVED, appointment_date__gte=today
            ),
            "overdue": mine.filter(
                status=Appointment.Status.APPROVED, appointment_date__lt=today
            ),
            "today": today,
        },
    )


@role_required(User.Role.OWNER)
def owner_dashboard(request):
    """Owner overview of the business."""

    today = timezone.localdate()
    appointments = Appointment.objects.all()
    context = {
        "counts": {
            "pending": appointments.filter(status=Appointment.Status.PENDING).count(),
            "today": appointments.filter(
                appointment_date=today, status__in=Appointment.OPEN_STATUSES
            ).count(),
            "completed": appointments.filter(
                status=Appointment.Status.COMPLETED
            ).count(),
            "customers": CustomerProfile.objects.count(),
            "barbers": BarberProfile.objects.filter(active=True).count(),
            "services": Service.objects.filter(is_active=True).count(),
            "locations": StoreLocation.objects.filter(is_active=True).count(),
        },
        "todays_appointments": appointments.filter(appointment_date=today)
        .select_related("customer__user", "barber__user", "service", "location")
        .order_by("start_time"),
    }
    return render(request, "accounts/owner_dashboard.html", context)


@role_required(User.Role.OWNER)
def owner_barbers(request):
    """List every barber, active or not (FR-56)."""

    barbers = BarberProfile.objects.select_related("user").order_by(
        "-active", "user__first_name"
    )
    return render(request, "accounts/owner_barbers.html", {"barbers": barbers})


@role_required(User.Role.OWNER)
def owner_barber_add(request):
    """Create a barber login and profile."""

    form = BarberAccountForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Barber added.")
        return redirect("owner_barbers")
    return render(
        request,
        "accounts/owner_form.html",
        {"form": form, "title": "Add a barber", "back": "owner_barbers"},
    )


@role_required(User.Role.OWNER)
def owner_barber_edit(request, pk):
    """Edit a barber's details or deactivate them."""

    barber = get_object_or_404(BarberProfile.objects.select_related("user"), pk=pk)
    form = BarberEditForm(request.POST or None, instance=barber)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Barber updated.")
        return redirect("owner_barbers")
    return render(
        request,
        "accounts/owner_form.html",
        {
            "form": form,
            "title": f"Edit {barber}",
            "back": "owner_barbers",
            "schedules": barber.schedules.select_related("location"),
        },
    )


@role_required(User.Role.OWNER)
def owner_customers(request):
    """List customers and how many appointments each has (FR-57)."""

    customers = CustomerProfile.objects.select_related("user").order_by(
        "user__first_name"
    )
    return render(request, "accounts/owner_customers.html", {"customers": customers})
