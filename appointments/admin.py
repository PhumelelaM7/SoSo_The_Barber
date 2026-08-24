from django.contrib import admin

from .models import Appointment, BarberSchedule


@admin.register(BarberSchedule)
class BarberScheduleAdmin(admin.ModelAdmin):
    """Configure barber schedules in Django Admin."""

    # Fields displayed in the barber schedule list.
    list_display = (
        "barber",
        "location",
        "day_of_week",
        "start_time",
        "end_time",
        "is_active",
    )

    # Filters available to the owner.
    list_filter = (
        "location",
        "day_of_week",
        "is_active",
    )

    # Fields that can be searched.
    search_fields = (
        "barber__user__username",
        "location__name",
    )


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """Configure appointments in Django Admin."""

    # Fields displayed in the appointment list.
    list_display = (
        "customer",
        "barber",
        "service",
        "appointment_date",
        "start_time",
        "end_time",
        "status",
    )

    # Filters available to the owner.
    list_filter = (
        "status",
        "appointment_date",
    )

    # Fields that can be searched.
    search_fields = (
        "customer__user__username",
        "barber__user__username",
        "service__name",
    )