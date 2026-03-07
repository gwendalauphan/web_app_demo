---
agent: "edit"
model: 'GPT-4.1'
description: "Refactor code for readability, maintainability, and lower complexity"
---

Refactor this code.

Goals:
- Improve readability and maintainability
- Reduce complexity
- Remove duplication
- Keep the behavior unchanged unless explicitly noted
- Align with the project architecture and existing conventions

Expected output:
1. A short summary of what should be improved
2. A refactoring plan in a few steps
3. The proposed code changes
4. Any trade-offs introduced
5. A quick regression checklist

Rules:
- Preserve public behavior and existing contracts.
- Prefer small, incremental refactors over a full rewrite.
- Reuse existing utilities and patterns from the project.
- Rename variables, methods, and classes only when it clearly improves understanding.
- If the refactor affects tests, update them too.
- Call out any part that should not be refactored yet.