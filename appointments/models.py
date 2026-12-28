from datetime import time

from django.core.exceptions import ValidationError
from django.db import models

from accounts.models import BarberProfile, CustomerProfile
from locations.models import StoreLocation
from services.models import Service


class BarberSchedule(models.Model):
    """Represent a barber's regular working schedule."""

    class Weekday(models.IntegerChoices):
        """Represent the days of the week."""

        MONDAY = 0, "Monday"
        TUESDAY = 1, "Tuesday"
        WEDNESDAY = 2, "Wednesday"
        THURSDAY = 3, "Thursday"
        FRIDAY = 4, "Friday"
        SATURDAY = 5, "Saturday"
        SUNDAY = 6, "Sunday"

    # Barber whose working schedule is being defined.
    barber = models.ForeignKey(
        BarberProfile,
        on_delete=models.PROTECT,
        related_name="schedules",
    )

    # Store where the barber will work during this schedule.
    location = models.ForeignKey(
        StoreLocation,
        on_delete=models.PROTECT,
        related_name="barber_schedules",
    )

    # Day of the week covered by this schedule.
    day_of_week = models.PositiveSmallIntegerField(
        choices=Weekday.choices,
    )

    # Time the barber starts working.
    start_time = models.TimeField()

    # Time the barber finishes working.
    end_time = models.TimeField()

    # Allows the owner to temporarily disable a schedule.
    is_active = models.BooleanField(
        default=True,
    )

    # Records when the schedule was created.
    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    # Records when the schedule was last updated.
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "day_of_week",
            "start_time",
        ]
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "barber",
                    "location",
                    "day_of_week",
                ],
                name="unique_barber_schedule_per_day",
            ),
        ]

    def clean(self):
        """Validate the barber's working hours."""

        # Field errors are reported separately; nothing to compare yet.
        if self.start_time is None or self.end_time is None:
            return

        shop_open = time(8, 0)
        shop_close = time(18, 0)

        if self.day_of_week == self.Weekday.SUNDAY:
            raise ValidationError(
                "The shop is closed on Sundays."
            )

        if self.start_time < shop_open:
            raise ValidationError(
                "A barber cannot start before 08:00."
            )

        if self.end_time > shop_close:
            raise ValidationError(
                "A barber cannot finish after 18:00."
            )

        if self.start_time >= self.end_time:
            raise ValidationError(
                "The start time must be before the end time."
            )

    def __str__(self):
        """Return a readable description of the schedule."""

        return (
            f"{self.barber} - "
            f"{self.location} - "
            f"{self.get_day_of_week_display()} - "
            f"{self.start_time:%H:%M} to "
            f"{self.end_time:%H:%M}"
        )


class Appointment(models.Model):
    """Represent a customer's requested barber appointment."""

    class Status(models.TextChoices):
        """Represent the possible appointment states."""

        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        CANCELLED = "CANCELLED", "Cancelled"
        COMPLETED = "COMPLETED", "Completed"

    # Customer requesting the appointment.
    customer = models.ForeignKey(
        CustomerProfile,
        on_delete=models.PROTECT,
        related_name="appointments",
    )

    # Barber assigned to the appointment.
    barber = models.ForeignKey(
        BarberProfile,
        on_delete=models.PROTECT,
        related_name="appointments",
    )

    # Store where the appointment will take place.
    location = models.ForeignKey(
        StoreLocation,
        on_delete=models.PROTECT,
        related_name="appointments",
    )

    # Service requested by the customer.
    service = models.ForeignKey(
        Service,
        on_delete=models.PROTECT,
        related_name="appointments",
    )

    # Date on which the appointment is requested.
    appointment_date = models.DateField()

    # Time at which the appointment begins.
    start_time = models.TimeField()

    # Time at which the appointment ends.
    end_time = models.TimeField()

    # Current state of the appointment.
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    # Optional instructions or requests from the customer.
    customer_notes = models.TextField(
        blank=True,
    )

    # Records when the appointment was created.
    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    # Records when the appointment was last updated.
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "appointment_date",
            "start_time",
        ]

    # Allowed status changes for each action a barber can take.
    BARBER_ACTIONS = {
        "approve": (Status.PENDING, Status.APPROVED),
        "reject": (Status.PENDING, Status.REJECTED),
        "complete": (Status.APPROVED, Status.COMPLETED),
    }

    # Statuses that still hold a time slot and can be cancelled.
    OPEN_STATUSES = (Status.PENDING, Status.APPROVED)

    @property
    def can_cancel(self):
        """Customers can cancel open appointments that have not passed."""

        from django.utils import timezone

        return (
            self.status in self.OPEN_STATUSES
            and self.appointment_date >= timezone.localdate()
        )

    def apply_barber_action(self, action):
        """Move the appointment to the next status for a barber action.

        Raises ValidationError when the change is not allowed, so an
        appointment can never jump to an invalid state (FR-103).
        """

        if action not in self.BARBER_ACTIONS:
            raise ValidationError("Unknown action.")

        required, new_status = self.BARBER_ACTIONS[action]
        if self.status != required:
            raise ValidationError(
                f"Only {required.label.lower()} appointments can be "
                f"marked {new_status.label.lower()}."
            )

        if action == "complete":
            from django.utils import timezone

            if self.appointment_date > timezone.localdate():
                raise ValidationError(
                    "An appointment can only be completed on or after its date."
                )

        self.status = new_status
        self.save(update_fields=["status", "updated_at"])

    def clean(self):
        """Validate the basic appointment data."""

        shop_open = time(8, 0)
        shop_close = time(18, 0)

        if self.appointment_date and self.appointment_date.weekday() == 6:
            raise ValidationError(
                "The shop is closed on Sundays."
            )

        if self.start_time < shop_open:
            raise ValidationError(
                "An appointment cannot start before 08:00."
            )

        if self.end_time > shop_close:
            raise ValidationError(
                "An appointment cannot finish after 18:00."
            )

        if self.start_time >= self.end_time:
            raise ValidationError(
                "The start time must be before the end time."
            )

        if not self.service.is_active:
            raise ValidationError(
                "This service is not currently available."
            )

        if not self.barber.active:
            raise ValidationError(
                "This barber is currently inactive."
            )

    def __str__(self):
        """Return a readable appointment description."""

        return (
            f"{self.customer} with {self.barber} at "
            f"{self.location} - "
            f"{self.appointment_date} "
            f"{self.start_time:%H:%M}"
        )