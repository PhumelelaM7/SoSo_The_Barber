"""Tests for registration, login redirects, role access and demo data."""

from datetime import time
from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from locations.models import StoreLocation
from appointments.models import BarberSchedule
from accounts.models import BarberProfile, CustomerProfile, User
from appointments.models import BarberSchedule
from services.models import Service

PASSWORD = "TestPassword123!"


class RegistrationTests(TestCase):
    def register(self, **overrides):
        data = {
            "username": "newcustomer",
            "first_name": "New",
            "last_name": "Customer",
            "email": "new@example.com",
            "phone_number": "0123456789",
            "password1": "A-strong-pass-123",
            "password2": "A-strong-pass-123",
        }
        data.update(overrides)
        return self.client.post(reverse("register"), data)

    def test_registration_creates_customer_with_profile_and_group(self):
        response = self.register()
        self.assertRedirects(response, reverse("dashboard"), target_status_code=302)
        user = User.objects.get(username="newcustomer")
        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertEqual(user.customer_profile.phone_number, "0123456789")
        self.assertTrue(user.groups.filter(name="Customer").exists())

    def test_role_cannot_be_chosen_on_signup(self):
        self.register(role="OWNER")
        self.assertEqual(User.objects.get().role, User.Role.CUSTOMER)

    def test_email_must_be_unique(self):
        User.objects.create_user(username="first", email="new@example.com", password=PASSWORD)
        response = self.register()
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="newcustomer").exists())

    def test_customer_can_update_profile(self):
        self.register()
        self.client.post(
            reverse("customer_profile"),
            {
                "first_name": "Changed",
                "last_name": "Customer",
                "email": "new@example.com",
                "phone_number": "0999",
            },
        )
        self.assertEqual(CustomerProfile.objects.get().phone_number, "0999")
        self.assertEqual(User.objects.get().first_name, "Changed")


class LoginAndAccessTests(TestCase):
    def setUp(self):
        for name, role in (
            ("cust", User.Role.CUSTOMER),
            ("barb", User.Role.BARBER),
            ("own", User.Role.OWNER),
        ):
            User.objects.create_user(username=name, password=PASSWORD, role=role)

    def login(self, username):
        return self.client.post(
            reverse("login"), {"username": username, "password": PASSWORD}, follow=True
        )

    def test_login_lands_on_role_dashboard(self):
        expected = {
            "cust": "customer_dashboard",
            "barb": "barber_dashboard",
            "own": "owner_dashboard",
        }
        for username, url_name in expected.items():
            response = self.login(username)
            self.assertEqual(response.redirect_chain[-1][0], reverse(url_name))
            self.client.logout()

    def test_users_are_placed_in_their_role_group(self):
        self.assertTrue(User.objects.get(username="barb").groups.filter(name="Barber").exists())
        user = User.objects.get(username="cust")
        user.role = User.Role.OWNER
        user.save()
        names = set(user.groups.values_list("name", flat=True))
        self.assertEqual(names, {"Owner"})

    def test_anonymous_users_are_sent_to_login(self):
        for name in ("customer_dashboard", "barber_dashboard", "owner_dashboard",
                     "book_appointment", "owner_barbers", "manage_services"):
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 302, name)
            self.assertIn(reverse("login"), response["Location"])

    def test_wrong_role_gets_403(self):
        self.client.login(username="cust", password=PASSWORD)
        for name in ("barber_dashboard", "owner_dashboard", "owner_barbers",
                     "manage_services", "manage_locations", "barber_schedule"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 403, name)
        self.client.logout()
        self.client.login(username="barb", password=PASSWORD)
        for name in ("customer_dashboard", "owner_dashboard", "book_appointment"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 403, name)

    def test_each_role_can_open_its_pages(self):
        pages = {
            "cust": ("customer_dashboard", "book_appointment", "my_appointments",
                     "customer_profile"),
            "barb": ("barber_dashboard", "barber_schedule"),
            "own": ("owner_dashboard", "owner_appointments", "owner_barbers",
                    "owner_barber_add", "owner_customers", "manage_services",
                    "service_add", "manage_locations", "location_add"),
        }
        for username, names in pages.items():
            self.client.login(username=username, password=PASSWORD)
            for name in names:
                self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)
            self.client.logout()


class OwnerBarberManagementTests(TestCase):
    def setUp(self):
        User.objects.create_user(username="own", password=PASSWORD, role=User.Role.OWNER)
        self.client.login(username="own", password=PASSWORD)

    def test_owner_adds_and_deactivates_barber(self):
        self.client.post(
            reverse("owner_barber_add"),
            {
                "username": "newbarber",
                "first_name": "New",
                "last_name": "Barber",
                "email": "barber@example.com",
                "phone_number": "0111",
                "password1": "A-strong-pass-123",
                "password2": "A-strong-pass-123",
            },
        )
        barber = BarberProfile.objects.get(user__username="newbarber")
        self.assertEqual(barber.user.role, User.Role.BARBER)
        self.assertTrue(barber.user.groups.filter(name="Barber").exists())

        self.client.post(
            reverse("owner_barber_edit", args=[barber.pk]),
            {
                "first_name": "New",
                "last_name": "Barber",
                "email": "barber@example.com",
                "phone_number": "0111",
                "commission_rate": "0",
            },
        )
        barber.refresh_from_db()
        self.assertFalse(barber.active)
        self.assertFalse(barber.user.is_active)


class SeedDemoTests(TestCase):
    def test_seed_demo_is_repeatable(self):
        for _ in range(2):
            call_command("seed_demo", password="x-demo-pass-1", stdout=StringIO())
        self.assertEqual(User.objects.filter(username__startswith="demo_").count(), 3)
        self.assertEqual(Service.objects.filter(is_active=True).count(), 20)
        self.assertEqual(StoreLocation.objects.filter(is_active=True).count(), 2)
        self.assertFalse(StoreLocation.objects.filter(name="Demo Shop").exists())
        self.assertEqual(BarberSchedule.objects.count(), 18)
        self.assertEqual(
            set(BarberSchedule.objects.values_list("start_time", flat=True)), {time(8, 0)}
        )
        self.assertFalse(
            BarberSchedule.objects.filter(
                day_of_week=BarberSchedule.Weekday.SUNDAY
            ).exists()
        )
        customer = User.objects.get(username="demo_customer")
        self.assertEqual(customer.get_full_name(), "Thabo Mokoena")
        self.assertEqual(customer.customer_profile.phone_number, "072 415 8920")
        self.assertTrue(self.client.login(username="demo_customer", password="x-demo-pass-1"))
