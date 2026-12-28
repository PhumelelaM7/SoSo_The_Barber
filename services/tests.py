from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from services.models import Service, ServiceCategory

PASSWORD = "TestPassword123!"


class ServiceCatalogueTests(TestCase):
    def setUp(self):
        self.cuts = ServiceCategory.objects.create(name="Haircuts")
        self.beard = ServiceCategory.objects.create(name="Beard services")
        Service.objects.create(name="Fade", category=self.cuts, price=200, duration_minutes=45)
        Service.objects.create(name="Beard Trim", category=self.beard, price=100, duration_minutes=30)
        Service.objects.create(
            name="Hidden", category=self.cuts, price=1, duration_minutes=10, is_active=False
        )

    def test_public_list_shows_only_active_services(self):
        response = self.client.get(reverse("service_list"))
        self.assertContains(response, "Fade")
        self.assertNotContains(response, "Hidden")

    def test_search_and_category_filter(self):
        response = self.client.get(reverse("service_list"), {"q": "beard"})
        self.assertContains(response, "Beard Trim")
        self.assertNotContains(response, '<h3 class="menu-name">Fade</h3>')
        response = self.client.get(reverse("service_list"), {"category": self.cuts.pk})
        self.assertContains(response, '<h3 class="menu-name">Fade</h3>')
        self.assertNotContains(response, "Beard Trim")

    def test_home_page_lists_active_services(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Fade")
        self.assertNotContains(response, "Hidden")

    def test_owner_can_add_and_deactivate_service(self):
        User.objects.create_user(username="own", password=PASSWORD, role=User.Role.OWNER)
        self.client.login(username="own", password=PASSWORD)
        self.client.post(
            reverse("service_add"),
            {"name": "Kids Cut", "category": self.cuts.pk, "price": "120",
             "duration_minutes": "30", "is_active": "on"},
        )
        service = Service.objects.get(name="Kids Cut")
        self.client.post(
            reverse("service_edit", args=[service.pk]),
            {"name": "Kids Cut", "category": self.cuts.pk, "price": "120",
             "duration_minutes": "30"},
        )
        service.refresh_from_db()
        self.assertFalse(service.is_active)
