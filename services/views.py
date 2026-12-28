from django.contrib import messages
from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import User
from accounts.roles import role_required

from .forms import ServiceForm
from .models import Service, ServiceCategory
from .ordering import category_sort_key, service_sort_key


def grouped_categories(services, category_id=""):
    """Active services grouped by category, in the shop's menu order."""

    categories = ServiceCategory.objects.prefetch_related(
        Prefetch("services", queryset=services, to_attr="active_services")
    )
    if category_id.isdigit():
        categories = categories.filter(pk=category_id)
    grouped = sorted(
        (c for c in categories if c.active_services), key=category_sort_key
    )
    for category in grouped:
        category.active_services = sorted(category.active_services, key=service_sort_key)
    return grouped


def service_list(request):
    """Public catalogue of active services, grouped by category.

    Supports a text search (FR-11) and a category filter (FR-12).
    """

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "")

    services = Service.objects.filter(is_active=True).order_by("name")
    if query:
        services = services.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    all_categories = sorted(
        ServiceCategory.objects.filter(services__is_active=True).distinct(),
        key=category_sort_key,
    )

    return render(
        request,
        "services/service_list.html",
        {
            "categories": grouped_categories(services, category_id),
            "all_categories": all_categories,
            "query": query,
            "category_id": category_id,
        },
    )


@role_required(User.Role.OWNER)
def manage_services(request):
    """Owner list of every service, active or not."""

    services = Service.objects.select_related("category").order_by(
        "-is_active", "name"
    )
    return render(request, "services/manage_services.html", {"services": services})


@role_required(User.Role.OWNER)
def service_add(request):
    form = ServiceForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service added.")
        return redirect("manage_services")
    return render(
        request,
        "accounts/owner_form.html",
        {"form": form, "title": "Add a service", "back": "manage_services"},
    )


@role_required(User.Role.OWNER)
def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)
    form = ServiceForm(request.POST or None, request.FILES or None, instance=service)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service updated.")
        return redirect("manage_services")
    return render(
        request,
        "accounts/owner_form.html",
        {"form": form, "title": f"Edit {service}", "back": "manage_services"},
    )
