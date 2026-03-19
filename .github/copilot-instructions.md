# Project Guidelines

## Code Style
This project is a simple Python web application built with Django. Keep changes small, readable, and aligned with standard Django conventions unless an existing file establishes a different pattern.

Prefer clear separation between project configuration, reusable apps, templates, static assets, and tests. When adding views, URLs, models, or forms, place them in the appropriate Django module instead of combining responsibilities.

## Architecture
Use the standard Django project layout with separate folders for:
- project configuration
- Django applications
- templates
- static files
- tests

The application includes a basic set of pages: home, about, contact, and a blog section. The home page should remain the main entry point and present a welcome message with links to the other pages.

Group feature code by domain. Keep page-oriented logic in the relevant app, keep shared configuration in the project config package, and keep presentation assets out of business logic modules.

## Build and Test
Dependencies are managed with `requirements.txt`. Prefer updating that file when adding or changing Python packages.

The project uses SQLite for development and PostgreSQL in production. Preserve that split when changing settings, environment handling, or deployment configuration.

The repository includes a `Dockerfile` for containerization. Keep container-related changes consistent with the Django runtime configuration and dependency setup.

When working on setup or maintenance tasks, verify and keep current the canonical commands for:
- dependency installation
- local development server
- test execution
- database migrations
- Docker image build and container startup

## Conventions
Use `.github/copilot-instructions.md` as the single workspace-wide instruction file unless the repository grows into a multi-area project that needs nested `AGENTS.md` files.

When adding new pages or blog features:
- register routes explicitly in Django URL configuration
- keep templates organized by app or feature
- place static assets in the dedicated static directory
- add or update tests alongside the related feature

When changing deployment or settings behavior, document any environment variables, database configuration rules, or Docker workflow changes in this file.


# Project-wide instructions
- Prefer small, readable functions.
- Do not introduce new dependencies unless necessary.
- Preserve backward compatibility unless explicitly requested.
- Add or update tests when changing business logic.
- Follow existing project structure and naming conventions.
- For Python code, use type hints whenever possible.

