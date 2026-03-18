from django.test import Client, TestCase
from django.urls import reverse


class PagesViewTests(TestCase):
    def setUp(self) -> None:
        self.client = Client()

    def test_home_page(self) -> None:
        response = self.client.get(reverse("pages:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome to Sight AI")
        self.assertContains(response, reverse("pages:about"))
        self.assertContains(response, reverse("pages:contact"))
        self.assertContains(response, reverse("blog:index"))

    def test_about_page(self) -> None:
        response = self.client.get(reverse("pages:about"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Sight AI")

    def test_contact_page(self) -> None:
        response = self.client.get(reverse("pages:contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Contact")