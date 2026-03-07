---
agent: "agent"
model: 'GPT-5.3-Codex'
description: "Improve code quality with focus on linting, typing, clarity, and maintainability"
tools: ["search/codebase", "edit/editFiles", "search", "execute/runInTerminal"]
---

Improve the code quality of this file or feature.

Focus on:
- readability
- consistency with project conventions
- typing
- lint issues
- dead code or duplication
- maintainability
- error handling
- testability

Expected output:
1. A quick quality assessment
2. A prioritized list of improvements
3. The code changes with explanation
4. Any suggested lint/type/test commands to run
5. Remaining issues that should be handled later

Rules:
- Do not change behavior unless necessary for correctness.
- Prefer practical improvements over cosmetic rewrites.
- Keep the diff as small as possible.
- Follow existing project patterns and naming conventions.
- If relevant, suggest stricter typing, clearer errors, safer defaults, or simpler control flow.
- Mention whether additional tests should be added.