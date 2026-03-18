````instructions
---
applyTo: "**"
---
# Angular App Builder House Rules

If the user asks to create an Angular app:

- Do not assume global `ng` is installed.
- Prefer `npx -p @angular/cli@<version> ng ...` so versions are reproducible.
- Do not use `cd`; use explicit paths with `--directory` or `npm --prefix`.
- Always ask the user for the target folder and confirm before creating files.

Handoffs (prompt-file based):
- Orchestrator: `/10-angular-orchestrator`
- Deps: `/11-angular-deps-installer`
- UI wireup: `/12-angular-wireup-bootstrap`

````
