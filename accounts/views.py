# Import Django's login function so the customer can be logged in
# automatically after successful registration.
from django.contrib.auth import login

# Import helpers for redirecting and rendering templates.
from django.shortcuts import redirect, render

# Import the customer registration form.
from .forms import CustomerRegistrationForm

# Import the customer profile and custom User models.
from .models import CustomerProfile, User


def register_customer(request):
    """Register a new customer account."""

    # Process the submitted registration form.
    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        # Continue only when all submitted data passes validation.
        if form.is_valid():
            # Create the User object without saving it immediately.
            user = form.save(commit=False)

            # Never accept the customer's role from the browser.
            # The backend assigns CUSTOMER explicitly.
            user.role = User.Role.CUSTOMER

            # Save the new customer account.
            user.save()

            # Create the profile associated with the new account.
            CustomerProfile.objects.create(
                user=user,
                phone_number=form.cleaned_data["phone_number"],
            )

            # Log the newly registered customer into the website.
            login(request, user)

            # Redirect to the home page after successful registration.
            return redirect("home")

    else:
        # Display an empty registration form for a new visitor.
        form = CustomerRegistrationForm()

    # Display the registration page with the form.
    return render(
        request,
        "accounts/register.html",
        {"form": form},
    )