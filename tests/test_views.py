import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestHomeView:
    def test_home_returns_200(self, client):
        response = client.get(reverse('home:index'))
        assert response.status_code == 200

    def test_home_contains_links(self, client):
        response = client.get(reverse('home:index'))
        content = response.content.decode()
        assert 'About' in content
        assert 'Contact' in content
        assert 'Blog' in content


@pytest.mark.django_db
class TestAboutView:
    def test_about_returns_200(self, client):
        response = client.get(reverse('about:index'))
        assert response.status_code == 200


@pytest.mark.django_db
class TestContactView:
    def test_contact_get_returns_200(self, client):
        response = client.get(reverse('contact:index'))
        assert response.status_code == 200

    def test_contact_post_valid(self, client):
        response = client.post(reverse('contact:index'), {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'Hello!',
        })
        assert response.status_code == 200


@pytest.mark.django_db
class TestBlogViews:
    def test_blog_list_returns_200(self, client):
        response = client.get(reverse('blog:list'))
        assert response.status_code == 200
