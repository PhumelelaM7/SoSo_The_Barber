# Import Django's login function so the customer can be logged in
# automatically after successful registration.
from django.contrib.auth import login

# Import the login_required decorator to protect dashboard views.
from django.contrib.auth.decorators import login_required

# Import helpers for redirecting and rendering templates.
from django.shortcuts import redirect, render

# Import the custom User model used by the application.
from .models import User

# Import the customer registration form.
from .forms import CustomerRegistrationForm


def register_customer(request):
    """Register a new customer account."""

    if request.method == "POST":
        # Create the registration form using the submitted data.
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            # Save the new customer account.
            user = form.save()

            # Log the newly registered customer in automatically.
            login(request, user)

            # Send the customer to the role-based dashboard.
            return redirect("dashboard")

    else:
        # Display an empty registration form for a new visitor.
        form = CustomerRegistrationForm()

    # Display the registration page.
    return render(
        request,
        "accounts/register.html",
        {"form": form},
    )


@login_required
def dashboard(request):
    """Send the authenticated user to the correct dashboard."""

    # Send customers to the customer dashboard.
    if request.user.role == User.Role.CUSTOMER:
        return redirect("customer_dashboard")

    # Send barbers to the barber dashboard.
    if request.user.role == User.Role.BARBER:
        return redirect("barber_dashboard")

    # Send the owner to the owner dashboard.
    if request.user.role == User.Role.OWNER:
        return redirect("owner_dashboard")

    # Fail safely if an unexpected role exists.
    return redirect("home")


@login_required
def customer_dashboard(request):
    """Display the customer dashboard."""

    # Only customers should access this dashboard.
    if request.user.role != User.Role.CUSTOMER:
        return redirect("dashboard")

    # Render the customer dashboard.
    return render(
        request,
        "accounts/customer_dashboard.html",
    )


@login_required
def barber_dashboard(request):
    """Display the barber dashboard."""

    # Only barbers should access this dashboard.
    if request.user.role != User.Role.BARBER:
        return redirect("dashboard")

    # Render the barber dashboard.
    return render(
        request,
        "accounts/barber_dashboard.html",
    )


@login_required
def owner_dashboard(request):
    """Display the owner dashboard."""

    # Only the owner should access this dashboard.
    if request.user.role != User.Role.OWNER:
        return redirect("dashboard")

    # Render the owner dashboard.
    return render(
        request,
        "accounts/owner_dashboard.html",
    )