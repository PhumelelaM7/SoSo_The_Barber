# Import Django's form functionality.
from django import forms

# Import Django's built-in secure user creation form.
from django.contrib.auth.forms import UserCreationForm

# Import the custom User model used by SoSo The Barber.
from django.db import transaction

from .models import BarberProfile, User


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

    def clean_email(self):
        """Email addresses must be unique (FR-01)."""

        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )
        return email

    def save(self, commit=True):
        """Always create the account with the CUSTOMER role."""

        user = super().save(commit=False)
        user.role = User.Role.CUSTOMER
        if commit:
            user.save()
        return user


class CustomerProfileForm(forms.ModelForm):
    """Lets a customer update their own details (FR-06)."""

    phone_number = forms.CharField(max_length=20, required=True)

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email")

    def __init__(self, *args, **kwargs):
        self.profile = kwargs.pop("profile")
        super().__init__(*args, **kwargs)
        self.fields["phone_number"].initial = self.profile.phone_number

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        taken = User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk)
        if taken.exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )
        return email

    def save(self, commit=True):
        user = super().save(commit=commit)
        self.profile.phone_number = self.cleaned_data["phone_number"]
        if commit:
            self.profile.save()
        return user

class BarberAccountForm(UserCreationForm):
    """Used by the owner to create a barber login and profile (FR-56)."""

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()
    phone_number = forms.CharField(max_length=20, required=False)
    bio = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)
    hire_date = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"})
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )
        return email

    def save(self, commit=True):
        with transaction.atomic():
            user = super().save(commit=False)
            user.role = User.Role.BARBER
            user.save()
            BarberProfile.objects.create(
                user=user,
                phone_number=self.cleaned_data["phone_number"],
                bio=self.cleaned_data["bio"],
                hire_date=self.cleaned_data["hire_date"],
            )
        return user


class BarberEditForm(forms.ModelForm):
    """Used by the owner to edit or deactivate a barber."""

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = BarberProfile
        fields = ("phone_number", "bio", "hire_date", "commission_rate", "active")
        widgets = {"hire_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user = self.instance.user
        for name in ("first_name", "last_name", "email"):
            self.fields[name].initial = getattr(user, name)
        # Show the user fields first.
        self.order_fields(["first_name", "last_name", "email"])

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        taken = User.objects.filter(email__iexact=email).exclude(
            pk=self.instance.user_id
        )
        if taken.exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )
        return email

    def save(self, commit=True):
        profile = super().save(commit=commit)
        user = profile.user
        for name in ("first_name", "last_name", "email"):
            setattr(user, name, self.cleaned_data[name])
        # A deactivated barber can no longer log in.
        user.is_active = profile.active
        if commit:
            user.save()
        return profile
