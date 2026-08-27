"""
URL configuration for soso_barber project.
"""

from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    # Django administration interface.
    path("admin/", admin.site.urls),

    # Authentication and account management.
    path("accounts/", include("accounts.urls")),

    # Public-facing website.
    path("", include("website.urls")),
]