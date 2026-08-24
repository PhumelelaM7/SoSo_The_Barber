# Import Django's form functionality.
from django import forms

# Import Django's built-in secure user creation form.
from django.contrib.auth.forms import UserCreationForm

# Import the custom User model used by SoSo The Barber.
from .models import User


class CustomerRegistrationForm(UserCreationForm):
    """Form used by customers to create an account."""

    # Collect the customer's first name during registration.
    first_name = forms.CharField(
        max_length=150,
        required=True,
    )

    # Collect the customer's last name during registration.
    last_name = forms.CharField(
        max_length=150,
        required=True,
    )

    # Collect an email address for account communication.
    email = forms.EmailField(
        required=True,
    )

    # Collect a phone number for appointment-related communication.
    phone_number = forms.CharField(
        max_length=20,
        required=True,
    )

    class Meta:
        """Define the model and fields used by the registration form."""

        # Use the project's custom User model.
        model = User

        # Deliberately exclude the role field.
        #
        # Customers must never be able to select their own role.
        # The server will automatically assign CUSTOMER.
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "password1",
            "password2",
        )