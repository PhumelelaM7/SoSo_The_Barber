from django.shortcuts import render

from locations.models import StoreLocation
from services.models import Service
from services.views import grouped_categories


def home(request):
    """Public home page with the price list, branches and shop offers."""

    return render(
        request,
        "website/home.html",
        {
            "categories": grouped_categories(
                Service.objects.filter(is_active=True).order_by("name")
            ),
            "locations": StoreLocation.objects.filter(is_active=True),
        },
    )
