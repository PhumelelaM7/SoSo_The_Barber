from django.contrib import admin

from .models import Service, ServiceCategory


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    """Configure the ServiceCategory model in Django admin."""

    # Display category information in the admin list.
    list_display = (
        "name",
        "parent",
        "created_at",
        "updated_at",
    )

    # Allow administrators to filter categories by parent category.
    list_filter = ("parent",)

    # Allow administrators to search category names.
    search_fields = ("name",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Configure the Service model in Django admin."""

    # Display service information in the admin list.
    list_display = (
        "name",
        "category",
        "price",
        "duration_minutes",
        "is_active",
        "created_at",
    )

    # Allow administrators to filter services by category and status.
    list_filter = (
        "category",
        "is_active",
    )

    # Allow administrators to search for services by name.
    search_fields = ("name",)

    # Sort services alphabetically by name.
    ordering = ("name",)