from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import BarberProfile, CustomerProfile, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Configure the custom User model for Django Admin."""

    fieldsets = UserAdmin.fieldsets + (
        ("SoSo The Barber Information", {"fields": ("role",)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("SoSo The Barber Information", {"fields": ("role",)}),
    )


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    """Configure customer profiles for Django Admin."""

    list_display = (
        "user",
        "phone_number",
        "loyalty_points",
        "created_at",
    )
    search_fields = (
        "user__username",
        "user__email",
        "phone_number",
    )


@admin.register(BarberProfile)
class BarberProfileAdmin(admin.ModelAdmin):
    """Configure barber profiles for Django Admin."""

    list_display = (
        "user",
        "commission_rate",
        "hire_date",
        "active",
    )
    list_filter = ("active",)
    search_fields = (
        "user__username",
        "user__email",
    )