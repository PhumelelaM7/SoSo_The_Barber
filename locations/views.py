from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import User
from accounts.roles import role_required

from .forms import StoreLocationForm
from .models import StoreLocation


def location_list(request):
    """Public list of active store locations."""

    return render(
        request,
        "locations/location_list.html",
        {"locations": StoreLocation.objects.filter(is_active=True)},
    )


@role_required(User.Role.OWNER)
def manage_locations(request):
    return render(
        request,
        "locations/manage_locations.html",
        {"locations": StoreLocation.objects.order_by("-is_active", "name")},
    )


@role_required(User.Role.OWNER)
def location_add(request):
    form = StoreLocationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Location added.")
        return redirect("manage_locations")
    return render(
        request,
        "accounts/owner_form.html",
        {"form": form, "title": "Add a location", "back": "manage_locations"},
    )


@role_required(User.Role.OWNER)
def location_edit(request, pk):
    location = get_object_or_404(StoreLocation, pk=pk)
    form = StoreLocationForm(request.POST or None, instance=location)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Location updated.")
        return redirect("manage_locations")
    return render(
        request,
        "accounts/owner_form.html",
        {"form": form, "title": f"Edit {location}", "back": "manage_locations"},
    )
