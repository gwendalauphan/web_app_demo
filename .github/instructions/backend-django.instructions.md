---
applyTo: "apps/**/*.py,config/**/*.py"
description: "Guidelines for Django backend code in apps/ and config/"
---

# Django backend instructions

- Follow existing Django project conventions before introducing new patterns.
- Keep business logic in the appropriate app layer and avoid putting complex logic directly in views.
- Prefer small, readable, testable functions and methods.
- Reuse existing services, utilities, serializers, forms, and mixins before creating new ones.
- Preserve backward compatibility unless explicitly asked to change behavior.

# Project structure

- `apps/` contains domain application code.
- `config/` contains project-level configuration such as settings, urls, wsgi, asgi, and shared startup configuration.
- Do not place business domain logic in `config/`.
- Keep code grouped by responsibility inside each app: models, views, serializers, services, selectors, tasks, admin, tests.

# Django coding practices

- Use class-based views only when they improve clarity; otherwise prefer the simplest readable approach.
- Keep views thin: validate input, call domain/service logic, return response.
- Put reusable business rules in services/selectors or dedicated helpers when appropriate.
- Keep models focused on domain data and lightweight domain behavior.
- Avoid duplicated ORM queries and watch for N+1 query issues.
- Use `select_related` and `prefetch_related` when relevant.
- Prefer Django ORM idioms over raw SQL unless there is a proven performance need.
- Use transactions when multiple writes must succeed or fail together.

# API and validation

- Validate all external inputs explicitly.
- Return clear, consistent error messages.
- Preserve existing API contracts unless a breaking change is explicitly requested.
- When changing API behavior, highlight impacted endpoints, payloads, and status codes.

# Settings and configuration

- In `config/`, prefer clear and explicit settings organization.
- Do not hardcode secrets, tokens, passwords, or environment-specific values.
- Read configuration from environment variables or existing settings helpers.
- Keep environment-specific behavior isolated in settings files or dedicated configuration modules.

# Security

- Follow Django security best practices already used in the project.
- Do not expose secrets in code, logs, tests, or examples.
- Be careful with authentication, permissions, CSRF, input validation, and unsafe deserialization.
- Flag any security-sensitive assumption before applying a change.

# Migrations

- When changing models, check whether a migration is needed.
- Keep migrations focused and aligned with the code change.
- Do not modify historical migrations unless explicitly requested.

# Testing

- Add or update tests for any business logic change.
- Prefer targeted unit tests first, then integration tests when needed.
- Cover nominal cases, edge cases, and failure cases.
- Mock external systems explicitly.
- Keep tests readable and deterministic.

# Response style

- Explain architectural choices briefly before large edits.
- For non-trivial changes, propose a short plan first.
- When information is missing, make the safest assumption based on the current codebase and state it clearly.
- When debugging, identify root cause, affected files, and the safest fix.