---*
agent: 'agent'
model: 'Claude Sonnet 4.6'
description: "Investigate and debug a backend or application issue"
tools: ["search/codebase", "edit/editFiles", "search", "execute/runInTerminal", "execute/getTerminalOutput", "read/terminalLastCommand"]
---

Help me debug this issue.

Context:
- Explain the likely root cause first.
- Inspect the relevant files and dependencies involved.
- If useful, trace the execution flow from entry point to failing code.
- Identify whether the issue is caused by logic, configuration, data, environment, typing, or dependencies.

Expected output:
1. A short diagnosis
2. The likely root cause
3. The impacted files / functions
4. A safe fix proposal
5. The exact code changes to apply
6. A short verification plan

Rules:
- Do not guess silently. State assumptions clearly.
- Prefer the smallest safe fix first.
- Highlight risks and side effects.
- If there are several plausible causes, rank them by likelihood.
- If logs or stack traces are available, use them explicitly.
- If tests are missing, propose one or two tests to prevent regression.