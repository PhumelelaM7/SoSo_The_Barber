from datetime import datetime, timedelta

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from accounts.models import BarberProfile

from .models import Appointment, BarberSchedule


# The shop operates Monday to Saturday, 08:00 to 18:00. Sunday closed.
OPENING_TIME = datetime.min.time().replace(hour=8, minute=0)
CLOSING_TIME = datetime.min.time().replace(hour=18, minute=0)


def get_available_slots(
    barber,
    location,
    service,
    booking_date,
    slot_interval=15,
):
    """
    Return available appointment start times for a barber,
    location, service, and date.
    """

    # Convert Python's Monday=0...Sunday=6 to the schedule's day value.
    day_of_week = booking_date.weekday()

    # Find the barber's active schedule for this location and day.
    schedule = BarberSchedule.objects.filter(
        barber=barber,
        location=location,
        day_of_week=day_of_week,
        is_active=True,
    ).first()

    # No schedule means the barber is unavailable. Sunday is closed.
    if schedule is None or day_of_week == BarberSchedule.Weekday.SUNDAY:
        return []

    # Use the barber's scheduled hours, kept inside shop hours.
    schedule_start = max(schedule.start_time, OPENING_TIME)
    schedule_end = min(schedule.end_time, CLOSING_TIME)

    # A service without a duration cannot be booked.
    if not service.duration_minutes:
        raise ValueError("The service has no duration set.")

    # Get the service duration.
    duration = timedelta(minutes=service.duration_minutes)

    # Retrieve the barber's existing appointments on this date at any
    # location, because a barber cannot be in two places at once.
    appointments = Appointment.objects.filter(
        barber=barber,
        appointment_date=booking_date,
    ).exclude(
        status__in=["REJECTED", "CANCELLED"],
    ).order_by(
        "start_time",
    )

    # Build a list of occupied time periods.
    occupied_periods = []

    for appointment in appointments:
        appointment_start = datetime.combine(
            booking_date,
            appointment.start_time,
        )

        appointment_end = datetime.combine(
            booking_date,
            appointment.end_time,
        )

        occupied_periods.append(
            (
                appointment_start,
                appointment_end,
            )
        )

    # Start generating possible slots from the barber's start time.
    current_time = datetime.combine(
        booking_date,
        schedule_start,
    )

    schedule_end_datetime = datetime.combine(
        booking_date,
        schedule_end,
    )

    available_slots = []

    # Slots that have already started today cannot be booked.
    now = timezone.localtime()
    if booking_date < now.date():
        return []
    earliest = None
    if booking_date == now.date():
        earliest = now.replace(tzinfo=None)

    while current_time + duration <= schedule_end_datetime:

        # Calculate when this potential appointment would finish.
        proposed_end = current_time + duration

        # Assume the slot is available until a conflict is found.
        conflict = False

        for occupied_start, occupied_end in occupied_periods:

            # Two time periods overlap when each starts before the other ends.
            if (
                current_time < occupied_end
                and proposed_end > occupied_start
            ):
                conflict = True
                break

        if earliest is not None and current_time <= earliest:
            conflict = True

        # Only return slots that do not conflict.
        if not conflict:
            available_slots.append(
                current_time.time()
            )

        # Move to the next possible slot.
        current_time += timedelta(
            minutes=slot_interval
        )

    return available_slots

def create_booking(
    customer,
    barber,
    location,
    service,
    booking_date,
    start_time,
    customer_notes="",
):
    """Create a PENDING booking request after re-checking availability.

    The barber row is locked while checking so two customers cannot
    take the same slot at the same moment (FR-20). On MariaDB this is a
    real row lock; SQLite serialises writes anyway.
    """

    with transaction.atomic():
        BarberProfile.objects.select_for_update().get(pk=barber.pk)

        if not location.is_active:
            raise ValidationError("This location is not taking bookings.")
        if not service.is_active:
            raise ValidationError("This service is not currently available.")
        if not barber.active:
            raise ValidationError("This barber is currently inactive.")

        slots = get_available_slots(barber, location, service, booking_date)
        if start_time not in slots:
            raise ValidationError(
                "That time is no longer available. Please pick another slot."
            )

        end_time = (
            datetime.combine(booking_date, start_time)
            + timedelta(minutes=service.duration_minutes)
        ).time()

        appointment = Appointment(
            customer=customer,
            barber=barber,
            location=location,
            service=service,
            appointment_date=booking_date,
            start_time=start_time,
            end_time=end_time,
            status=Appointment.Status.PENDING,
            customer_notes=customer_notes,
        )
        appointment.full_clean()
        appointment.save()
        return appointment
