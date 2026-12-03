from django.db import models


class ServiceCategory(models.Model):
    """Represents a category or subcategory used to organise services."""

    # Name displayed to customers in the service catalogue.
    name = models.CharField(max_length=100)

    # Allows categories to have optional parent categories.
    parent = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="subcategories",
    )

    # Records when the category was created.
    created_at = models.DateTimeField(auto_now_add=True)

    # Records when the category was last updated.
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"
        ordering = ["name"]

    def __str__(self):
        """Return the category name."""
        return self.name


class Service(models.Model):
    """Represents an individual service offered by the barber shop."""

    # Name of the service displayed to customers.
    name = models.CharField(max_length=150)

    # Description shown to customers on the service catalogue (FR-09).
    description = models.TextField(blank=True)

    # Optional photo shown to customers on the service catalogue (FR-09).
    image = models.ImageField(
        upload_to="services/",
        blank=True,
        null=True,
    )

    # Category or subcategory that the service belongs to.
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.PROTECT,
        related_name="services",
    )

    # Price charged for the service.
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    # Estimated time required to complete the service.
    duration_minutes = models.PositiveIntegerField()

    # Indicates whether customers can currently book the service.
    is_active = models.BooleanField(default=True)

    # Records when the service was created.
    created_at = models.DateTimeField(auto_now_add=True)

    # Records when the service was last updated.
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        """Return the service name."""
        return self.name