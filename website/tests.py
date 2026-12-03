from django.test import TestCase
from django.urls import reverse


class HomeGalleryTests(TestCase):
    def test_home_page_includes_gallery_and_instagram_link(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'id="gallery"')
        self.assertContains(response, "Fresh Cuts")
        self.assertContains(response, "https://www.instagram.com/sosodabarber/")
        self.assertContains(response, 'rel="noopener"')
