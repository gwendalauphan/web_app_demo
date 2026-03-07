---
applyTo: ".github/workflows/**/*.yml,Jenkinsfile"
description: "CI/CD conventions"
---

- Prefer GitHub Actions conventions already used in the repo.
- Keep jobs modular and readable.
- Reuse existing actions before introducing new ones.
- Make caching explicit.
- Do not expose secrets in logs.
