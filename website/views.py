from django.shortcuts import render

from locations.models import StoreLocation
from services.models import Service


def home(request):
    """Public home page with the current services and locations."""

    return render(
        request,
        "website/home.html",
        {
            "services": Service.objects.filter(is_active=True)
            .select_related("category")
            .order_by("category__name", "name")[:8],
            "locations": StoreLocation.objects.filter(is_active=True),
        },
    )
