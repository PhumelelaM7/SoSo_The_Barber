from datetime import datetime, timedelta

from django.utils import timezone

from .models import Appointment, BarberSchedule


# The shop operates between 09:00 and 18:00.
OPENING_TIME = datetime.min.time().replace(hour=9, minute=0)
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

    # No schedule means the barber is unavailable.
    if schedule is None:
        return []

    # Use the barber's scheduled hours.
    schedule_start = schedule.start_time
    schedule_end = schedule.end_time

    # Get the service duration.
    duration = timedelta(minutes=service.duration_minutes)

    # Retrieve existing appointments for this barber, location, and date.
    appointments = Appointment.objects.filter(
        barber=barber,
        location=location,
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