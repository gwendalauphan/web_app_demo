# web_app_demo

Simple Django web application for Sight AI.

The project follows a standard Django layout with separate areas for configuration, applications, templates, static files, and tests. It includes basic pages for home, about, and contact, plus a blog section. The home page serves as the main entry point and links to the other pages.

Development uses SQLite by default, while production-style container configuration uses PostgreSQL. Dependencies are managed through `requirements.txt`, and the repository includes `Dockerfile`, `docker-compose.yml`, `.env`, and `Jenkinsfile` for containerization and CI bootstrapping.

## Structure

- `config/`: Django project configuration, settings, and root URL routing.
- `pages/`: Core app for the home, about, and contact pages.
- `blog/`: Blog app with its own routes and tests.
- `templates/`: Shared and app-specific Django templates.
- `static/`: Shared static assets.

## Common Commands

- Install dependencies: `pip install -r requirements.txt`
- Run the development server: `python manage.py runserver`
- Run tests: `python manage.py test`
- Start the Docker stack: `docker compose up --build`
