from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def home_view(request: HttpRequest) -> HttpResponse:
    links = [
        {"label": "About", "url_name": "about"},
        {"label": "Contact", "url_name": "contact"},
        {"label": "Blog", "url_name": "blog:index"},
    ]
    context = {
        "page_title": "Home",
        "welcome_message": "Welcome to the Sight AI web application demo.",
        "links": links,
    }
    return render(request, "pages/home.html", context)


def about_view(request: HttpRequest) -> HttpResponse:
    context = {
        "page_title": "About",
        "description": "This Django application provides a simple multi-page site with a blog section.",
    }
    return render(request, "pages/about.html", context)


def contact_view(request: HttpRequest) -> HttpResponse:
    context = {
        "page_title": "Contact",
        "email": "contact@sightai.local",
    }
    return render(request, "pages/contact.html", context)