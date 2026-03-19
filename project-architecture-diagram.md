# Project Architecture Diagram

This diagram summarizes the current Django project structure, its runtime entry points, app boundaries, data configuration, and delivery tooling.

```mermaid
flowchart TD
    User[Browser / User] --> Web[Docker Compose web service]
    Web --> Django[Django app\nmanage.py + config/]
    Web --> Env[.env variables]
    Web --> Req[requirements.txt]
    Docker[Dockerfile] --> Web
    Compose[docker-compose.yml] --> Web
    Compose --> Db[(PostgreSQL container)]

    Django --> URLs[config/urls.py]
    Django --> Settings[config/settings.py]
    Django --> WSGI[config/wsgi.py]
    Django --> ASGI[config/asgi.py]

    URLs --> Pages[pages app]
    URLs --> Blog[blog app]
    URLs --> Admin[admin/]

    Pages --> PagesViews[views.py\nhome/about/contact]
    Pages --> PagesModels[models.py\nContactMessage]
    PagesViews --> PagesTemplates[templates/pages/*.html]

    Blog --> BlogViews[views.py\nblog index]
    Blog --> BlogModels[models.py\nBlogPost]
    BlogViews --> BlogTemplates[templates/blog/*.html]

    Settings --> Static[static/css/site.css]
    Settings --> SQLite[(SQLite dev DB)]
    Settings --> Postgres[(PostgreSQL prod DB)]

    Tests[tests/] --> PagesTests[tests/pages/test_views.py]
    Tests --> BlogTests[tests/blog/test_views.py]
    CI[Jenkinsfile] --> Tests
```

## Reading Notes

- `manage.py` and `config/` are the main Django entry points.
- `config/settings.py` switches between SQLite for development and PostgreSQL when `DJANGO_USE_POSTGRES=true`.
- `config/urls.py` routes the root pages to `pages` and `/blog/` to `blog`.
- Templates are shared under `templates/`, while static assets are served from `static/`.
- Container orchestration is handled by `docker-compose.yml`, image build by `Dockerfile`, and CI test/build flow by `Jenkinsfile`.