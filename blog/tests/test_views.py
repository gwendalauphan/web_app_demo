from django.test import Client, TestCase
from django.urls import reverse


class BlogViewTests(TestCase):
    def setUp(self) -> None:
        self.client = Client()

    def test_blog_index_page(self) -> None:
        response = self.client.get(reverse("blog:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blog")