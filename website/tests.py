from django.test import TestCase
from django.urls import reverse


class HomeGalleryTests(TestCase):
    def test_home_page_includes_gallery_and_instagram_link(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="gallery"')
        self.assertContains(response, "Fresh Cuts")
        self.assertContains(response, "https://www.instagram.com/sosodabarber/")
        self.assertContains(response, 'rel="noopener"')


class HomeBarbersTests(TestCase):
    def setUp(self):
        from accounts.models import BarberProfile, User

        lead = User.objects.create_user(
            username="lead_login", password="x", first_name="Soso", last_name="M.",
            role=User.Role.BARBER,
        )
        BarberProfile.objects.create(user=lead, bio="Founder and lead barber.")
        other = User.objects.create_user(
            username="other_login", password="x", first_name="Siya",
            last_name="Ndlovu", role=User.Role.BARBER,
        )
        BarberProfile.objects.create(user=other, bio="Clean fades.")
        inactive = User.objects.create_user(
            username="inactive_login", password="x", first_name="Hidden",
            last_name="Barber", role=User.Role.BARBER,
        )
        BarberProfile.objects.create(user=inactive, active=False)

    def test_home_page_lists_active_barbers_founder_first(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="barbers"')
        self.assertContains(response, "In The Chair")
        self.assertContains(response, "Soso M.")
        self.assertContains(response, "Founder &amp; Lead Barber")
        self.assertContains(response, "Siya Ndlovu")
        self.assertNotContains(response, "Hidden Barber")
        names = [b["name"] for b in response.context["barbers"]]
        self.assertEqual(names, ["Soso M.", "Siya Ndlovu"])
        lead_id = response.context["barbers"][0]["id"]
        self.assertContains(
            response, f'{reverse("book_appointment")}?barber={lead_id}'
        )
        self.assertNotContains(response, "demo")

    def test_home_page_shows_heritage_details(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Cape Town Barbershop")
        self.assertContains(response, "brass-rule")
        self.assertContains(response, "From The Chair")
        self.assertContains(response, "@sosodabarber")
