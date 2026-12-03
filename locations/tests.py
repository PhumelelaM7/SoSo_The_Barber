from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from locations.models import StoreLocation

PASSWORD = "TestPassword123!"


class LocationTests(TestCase):
    def test_public_list_shows_only_active_locations(self):
        StoreLocation.objects.create(name="Open Shop", address="A", latitude=0, longitude=0)
        StoreLocation.objects.create(
            name="Closed Shop", address="B", latitude=0, longitude=0, is_active=False
        )
        response = self.client.get(reverse("location_list"))
        self.assertContains(response, "Open Shop")
        self.assertNotContains(response, "Closed Shop")

    def test_owner_can_add_location(self):
        User.objects.create_user(username="own", password=PASSWORD, role=User.Role.OWNER)
        self.client.login(username="own", password=PASSWORD)
        self.client.post(
            reverse("location_add"),
            {"name": "New Shop", "address": "C", "latitude": "0", "longitude": "0",
             "is_active": "on"},
        )
        self.assertTrue(StoreLocation.objects.filter(name="New Shop").exists())
