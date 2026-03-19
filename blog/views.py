from datetime import datetime

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.utils import timezone


def index_view(request: HttpRequest) -> HttpResponse:
    posts = [
        {
            "title": "Launching the Sight AI demo site",
            "summary": "A first look at the project structure, pages, and development workflow.",
            "published_at": timezone.make_aware(datetime(2026, 3, 19, 9, 0, 0)),
        },
        {
            "title": "Why Django fits this project",
            "summary": "A short note on using Django for a simple, structured web application.",
            "published_at": timezone.make_aware(datetime(2026, 3, 18, 14, 30, 0)),
        },
    ]
    context = {
        "page_title": "Blog",
        "posts": posts,
    }
    return render(request, "blog/index.html", context)