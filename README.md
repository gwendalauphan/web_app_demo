# web_app_demo

Web Application for Sight AI event purpose.

## CI/CD (GitHub Actions)

The project uses GitHub Actions in `.github/workflows/ci-cd.yml`.

### Pipeline behavior

1. On every push and pull request:
	- install Python dependencies
	- run `pytest --tb=short`
2. On push events:
	- build Docker image
3. On pushes to `main`:
	- log in to Docker Hub
	- push image tagged with the short commit SHA

### Required repository secrets

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

### Image naming

- Local build tag (non-main push): `web_app_demo:<short_sha>`
- Docker Hub tag (main push): `<DOCKERHUB_USERNAME>/web_app_demo:<short_sha>`
