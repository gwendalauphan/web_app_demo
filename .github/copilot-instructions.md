# Project Guidelines

## Project State
This repository is a simple Django web application for Sight AI.
The application includes a home page, about page, contact page, and a blog section, with the home page linking to the other sections.
Keep this file and the README aligned whenever the project structure, runtime, or deployment setup changes.

## Architecture
Follow the standard Django project layout.
Keep configuration, Django apps, templates, static assets, and tests in separate directories with clear ownership.
Prefer reusable Django apps for distinct features such as the blog section rather than placing all views in a single module.
Treat any checked-in `venv/` directory as machine-specific and not as a shared project runtime.

## Build and Test
Dependencies are managed with `requirements.txt`.
Use SQLite for local development and PostgreSQL for production configuration.
Prefer Django-native commands as the default workflow: install with `pip install -r requirements.txt`, run development tasks with `python manage.py ...`, and run tests with `python manage.py test` unless the repository defines a different command.
If Docker or test automation changes, document the exact commands here and in the README.

## Deployment
The project includes a `Dockerfile` for containerized builds and deployment workflows.
Keep environment-specific settings explicit so development uses SQLite while production uses PostgreSQL-backed configuration.
Do not commit secrets or production credentials.

## Conventions
Preserve Django conventions for URL routing, app boundaries, template organization, and static file handling.
Add or update tests alongside feature changes, especially for page routing, rendered content, and blog behavior.
Preserve the existing Python-oriented ignore rules unless the project intentionally moves to a different stack.

# Project-wide instructions
- Prefer small, readable functions.
- Do not introduce new dependencies unless necessary.
- Preserve backward compatibility unless explicitly requested.
- Add or update tests when changing business logic.
- Follow existing project structure and naming conventions.
- For Python code, use type hints whenever possible.
