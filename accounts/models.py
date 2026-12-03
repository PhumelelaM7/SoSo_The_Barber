from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model for the SoSo The Barber application."""

    class Role(models.TextChoices):
        """Available roles within the barber shop system."""

        CUSTOMER = "CUSTOMER", "Customer"
        BARBER = "BARBER", "Barber"
        OWNER = "OWNER", "Owner"

    # Defines the user's role within the application.
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
    )


    @property
    def is_customer(self):
        return self.role == self.Role.CUSTOMER

    @property
    def is_barber(self):
        return self.role == self.Role.BARBER

    @property
    def is_owner(self):
        return self.role == self.Role.OWNER


class CustomerProfile(models.Model):
    """Store information specific to a customer."""

    # Connects the customer profile to the application's user account.
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="customer_profile",
    )

    # Stores the customer's contact telephone number.
    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    # Stores the customer's accumulated loyalty points.
    loyalty_points = models.PositiveIntegerField(
        default=0,
    )

    # Records when the customer profile was created.
    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        """Return the customer's username."""

        return self.user.get_full_name() or self.user.get_username()


class BarberProfile(models.Model):
    """Store information specific to a barber."""

    # Connects the barber profile to the application's user account.
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="barber_profile",
    )

    # Stores an optional description of the barber.
    bio = models.TextField(
        blank=True,
    )

    # Stores the barber's contact telephone number.
    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    # Stores the percentage commission earned by the barber.
    commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
    )

    # Records the date the barber joined the business.
    hire_date = models.DateField(
        null=True,
        blank=True,
    )

    # Determines whether the barber is currently active.
    active = models.BooleanField(
        default=True,
    )

    def __str__(self):
        """Return the barber's username."""

        return self.user.get_full_name() or self.user.get_username()