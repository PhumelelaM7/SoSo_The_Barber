from django.db import models


class StoreLocation(models.Model):
    """Represent a physical SoSo The Barber store location."""

    # Name displayed to customers.
    name = models.CharField(
        max_length=100,
        unique=True,
    )

    # Physical address of the store.
    address = models.TextField()

    # GPS latitude of the physical store.
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
    )

    # GPS longitude of the physical store.
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
    )

    # Determines whether customers can currently select this location.
    is_active = models.BooleanField(
        default=True,
    )

    # Records when the location was created.
    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    # Records when the location was last updated.
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        """Configure how store locations are represented."""

        # Display locations alphabetically.
        ordering = ["name"]

        # Use clear names in Django Admin.
        verbose_name = "Store Location"
        verbose_name_plural = "Store Locations"

    def __str__(self):
        """Return the store location name."""

        return self.name