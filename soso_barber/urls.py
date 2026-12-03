"""
URL configuration for soso_barber project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    # Django administration interface.
    path("admin/", admin.site.urls),

    # Authentication, dashboards and owner management of people.
    path("accounts/", include("accounts.urls")),

    # Booking, appointment status changes and barber schedules.
    path("appointments/", include("appointments.urls")),

    # Service catalogue and owner service management.
    path("services/", include("services.urls")),

    # Store locations and owner location management.
    path("locations/", include("locations.urls")),

    # Public-facing website.
    path("", include("website.urls")),
]

if settings.DEBUG:
    # Serve uploaded files such as service images during development.
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
