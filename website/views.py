from django.db.models import Prefetch
from django.shortcuts import render

from accounts.models import BarberProfile
from appointments.models import BarberSchedule
from locations.models import StoreLocation
from services.models import Service
from services.views import grouped_categories

# Short, public branch labels for the barber cards.
BRANCH_LABELS = {
    "Cape Town CBD (Plein Street)": "Cape Town CBD \u00b7 55 Plein Street",
}


def _monogram(first_name, last_name, fallback):
    letters = [part[0] for part in (first_name, last_name) if part]
    if not letters:
        letters = [fallback[0]] if fallback else ["S"]
    return "".join(letters).upper()


def home_barbers():
    """Active barbers for the home page, with branch, role and monogram."""

    profiles = (
        BarberProfile.objects.filter(active=True, user__is_active=True)
        .select_related("user")
        .prefetch_related(
            Prefetch(
                "schedules",
                queryset=BarberSchedule.objects.filter(
                    is_active=True, location__is_active=True
                ).select_related("location"),
                to_attr="active_schedules",
            )
        )
        .order_by("pk")
    )
    barbers = []
    for profile in profiles:
        user = profile.user
        branches = []
        for schedule in profile.active_schedules:
            name = schedule.location.name
            label = BRANCH_LABELS.get(name, name)
            if label not in branches:
                branches.append(label)
        is_lead = "founder" in profile.bio.lower()
        barbers.append(
            {
                "id": profile.pk,
                "name": str(profile),
                "first_name": user.first_name or str(profile),
                "role": "Founder & Lead Barber" if is_lead else "Barber",
                "branch": " & ".join(branches),
                "bio": profile.bio,
                "monogram": _monogram(
                    user.first_name, user.last_name, user.get_username()
                ),
                "is_lead": is_lead,
            }
        )
    # Founder first, then the rest in the order they joined.
    barbers.sort(key=lambda b: not b["is_lead"])
    return barbers


def home(request):
    """Public home page with the price list, barbers, branches and offers."""

    return render(
        request,
        "website/home.html",
        {
            "categories": grouped_categories(
                Service.objects.filter(is_active=True).order_by("name")
            ),
            "locations": StoreLocation.objects.filter(is_active=True),
            "barbers": home_barbers(),
        },
    )
