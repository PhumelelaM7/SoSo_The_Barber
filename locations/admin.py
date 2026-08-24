from django.contrib import admin

from .models import StoreLocation


@admin.register(StoreLocation)
class StoreLocationAdmin(admin.ModelAdmin):
    """Configure StoreLocation management in Django Admin."""

    # Fields displayed in the location list.
    list_display = (
        "name",
        "address",
        "latitude",
        "longitude",
        "is_active",
    )

    # Allow the owner to filter locations by active status.
    list_filter = (
        "is_active",
    )

    # Allow the owner to search by name and address.
    search_fields = (
        "name",
        "address",
    )
