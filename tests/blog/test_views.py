from django.test import SimpleTestCase
from django.urls import reverse


class BlogViewTests(SimpleTestCase):
    def test_blog_index_renders(self) -> None:
        response = self.client.get(reverse("blog:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Launching the Sight AI demo site")