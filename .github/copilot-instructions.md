# Copilot Instructions

## Project Overview

`web_app_demo` is a Django web application built for Sight AI event purposes. It exposes several pages: **home**, **about**, **contact**, and a **blog** section.

## Code Style

- 4 spaces indentation (Python/Django)
- Follow PEP 8 for Python code
- Use descriptive variable and function names; keep views small and single-purpose
- Django templates use 2-space indentation

## Architecture

```
web_app_demo/
├── config/          # Django project settings (settings.py, urls.py, wsgi.py, asgi.py)
├── apps/
│   ├── home/        # Home page app
│   ├── about/       # About page app
│   ├── contact/     # Contact page app (form handling)
│   └── blog/        # Blog section app (list + detail views)
├── templates/       # Project-wide HTML templates
├── static/          # Static files (CSS, JS, images)
├── tests/           # Project-wide tests
├── requirements.txt
└── Dockerfile
```

- **Backend:** Django (Python)
- **Database:** PostgreSQL in production, SQLite for local development (controlled via `DATABASE_URL` env var)
- **Containerization:** Docker (`Dockerfile` at project root)

## Build and Test

```bash
# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Start development server (uses SQLite by default)
python manage.py runserver

# Run tests
pytest          # or: python manage.py test

# Build and run with Docker
docker build -t web_app_demo .
docker run -p 8000:8000 web_app_demo
```

## Project Conventions

- App-specific URLs are defined in each app's `urls.py` and included in `config/urls.py`
- Templates follow `templates/<app_name>/<template>.html` naming
- Static files live under `static/<app_name>/`
- Settings split by environment via environment variables (e.g. `DJANGO_SETTINGS_MODULE`, `DATABASE_URL`)
- Tests live in `tests/` at the project level and/or in each app's `tests.py`

## Integration Points

- **Database:** PostgreSQL (production) via `DATABASE_URL` env var; SQLite (development, default)
- **Static files:** Served via Django in dev; configure `STATIC_ROOT` + a CDN/whitenoise for production

## Security

- Never commit secrets or API keys; use environment variables (`.env`, not committed)
- `SECRET_KEY`, `DATABASE_URL`, and `DEBUG` must be set via environment variables in production
- Use Django's built-in CSRF protection; never disable it for public forms

