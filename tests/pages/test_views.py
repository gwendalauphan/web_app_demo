from django.test import SimpleTestCase
from django.urls import reverse


class PagesViewTests(SimpleTestCase):
    def test_home_page_renders(self) -> None:
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome to the Sight AI web application demo.")

    def test_about_page_renders(self) -> None:
        response = self.client.get(reverse("about"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "simple multi-page site")

    def test_contact_page_renders(self) -> None:
        response = self.client.get(reverse("contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "contact@sightai.local")