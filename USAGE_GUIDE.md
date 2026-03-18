# Agent Factory: How to use this kit (end-to-end)

This guide explains how to use the **agent-factory-skeleton** folder to create a repeatable workflow where a user can build an Angular app by:

1) running prompt files (specialist “agents”) in VS Code Copilot Chat
2) answering questions
3) approving terminal commands

It also explains which files you edit to customize the behavior (brand rules, dependencies, logos, etc.).

---

## Big idea (simple mental model)

Think of this as a **school workbook + a helpful robot**:

- **Prompt files** are the workbook pages: “Do step 1, then step 2…”.
- **Instruction files** are classroom rules: “Don’t `cd`, use these folders, follow our brand guide…”.
- **Copilot Agent mode** is the robot helper that can edit files + suggest commands, but you still approve actions.
- **(Optional) GitHub Actions** is the teacher that can run checks on push so the process is repeatable.

---

## What you should copy into your real repo

This training repo contains the kit under:

- `agent-factory-skeleton/`

For a real project, you usually copy these pieces into the *root* of your new repository:

- `.github/prompts/*`
- `.github/instructions/*`
- any `config/*` files you want the prompts to read
- any `scripts/*` verifiers you want CI to run

Why copy into the root?
- VS Code prompt files are typically discovered from `.github/prompts/` in the workspace.
- VS Code custom instruction files are typically discovered from `.github/instructions/`.

If you keep them nested under `agent-factory-skeleton/`, it still works as a reference library, but your team will have a smoother experience if prompts/instructions live at the repo root.

---

## Prerequisites (for the user running the prompts)

- VS Code with GitHub Copilot + Copilot Chat installed
- Copilot Chat set to **Agent** mode (not Ask/Edit)
- Node.js + npm installed
- Internet access (to download Angular CLI and npm packages)

Note: The prompts are designed so users do **not** need global `ng` installed.

---

## Where the “house rules” live

These files define your defaults and constraints:

- `.github/instructions/angular_app_builder.instructions.md`
  - Rules like: don’t assume global `ng`, prefer `npx -p @angular/cli@<version>`, don’t `cd`, confirm target folder.

- `.github/instructions/app_builder.instructions.md`
  - General app-building rules and the “definition of done” style checklist.

You customize your company standards by editing these instruction files.

---

## Where your brand assets live (logos/icons)

This file is the local “source of truth” mapping for app type → logo URL:

- `config/brand-assets.example.json`

Update it for your real environment:

- `brandGuideUrl`: your brand guide website
- `iconCssCdnUrl`: your icon font / css URL
- `appTypes`: Nexus / EZ / AmtOne logo URLs

Why do this as a file?
- So the agent can read one predictable place instead of “remembering” URLs.

---

## The actual orchestration flow (what your teammate runs)

### Step 0 — Start with a new chat

In VS Code Copilot Chat:
- click the `+` to start a new chat session (recommended)
- select **Agent** mode

### Step 1 — Preflight checks (Node/npm readiness)

Run:

- `/09-angular-preflight`

What it does:
- asks which Angular major version you want
- checks `node`, `npm`, and `npx`
- if needed, proposes a safe upgrade path (with your approval)

Output you want to see:
- a clear “READY” message

### Step 2 — Orchestrator scaffolds the Angular app

Run:

- `/10-angular-orchestrator`

What it asks:
- app name
- Angular major version (17/18/latest)
- parent folder (default `frontend/`)
- confirms your current folder is correct
- asks what app type (Nexus/EZ/AmtOne) so it knows which logo to use

What it does (after your approval):
- uses a versioned CLI via `npx -p @angular/cli@<VERSION> ...`
- scaffolds an Angular CLI project with routing enabled

Important:
- The orchestrator will not `cd` for you.
- If you are in the wrong folder, it will tell you to manually `cd` first.

### Step 3 — Install company-standard dependencies

Run:

- `/11-angular-deps-installer`

What it does:
- asks for the Angular app path (example: `frontend/my-app`)
- confirms `package.json` exists
- asks permission to install your standard packages

Default packages in the prompt:
- `foundation` (your Material 3 overrides + palette)
- `sauce` (your grid system)

Note:
- If your real package names are scoped (example: `@company/foundation`), update the prompt file.

### Step 4 — UI Wireup Specialist (requirements-driven)

Run:

- `/13-angular-requirements-ui`

What it does:
- asks if you have BA requirements to paste
- uses those requirements to create:
  - a basic app shell (header/logo/nav/content)
  - routes (placeholders are fine, but named from requirements)
- applies brand rules:
  - imports/uses `foundation` and `sauce`
  - injects icon CDN CSS into `src/index.html`

What you should provide in chat (example requirements paste):
- “Users can view a dashboard.”
- “There is a Settings page.”
- “Clicking Save shows confirmation.”

Tip:
- If you paste requirements in a structured list, the agent will do a better job mapping them to routes/components.

### Step 5 — Quality gate + build + serve

Run:

- `/40-angular-build-test-serve`

What it does:
- asks permission to run:
  - lint
  - unit tests
  - build
- if something fails:
  - it should explain the error
  - propose a fix
  - ask permission to apply it
- then it asks to run the dev server

---

## How to customize the dependencies

Open and edit:

- `.github/prompts/11-angular-deps-installer.prompt.md`

Change the default dependency list to match your real stack, for example:
- `foundation`
- `sauce`
- Angular Material packages (if not already included by your foundation package)
- anything else your company requires

---

## How to customize the UX/branding rules

Edit these:

- `.github/prompts/13-angular-requirements-ui.prompt.md`
  - This is where you define the “always do this for every app” wiring.

- `config/brand-assets.example.json`
  - This is how the agent chooses logo URLs based on app type.

---

## Optional: adding automated verification (GitHub Actions)

This kit includes a simple example verifier flow:

- `.github/workflows/step-1-verify.yml`
- `scripts/verify_step_1.py`

In a real repo, you can expand this idea so that each step has a verifier:

- verify Angular app exists
- verify `foundation` + `sauce` installed
- verify `index.html` contains icon CDN link
- verify `npm test` passes

This turns your process into something you can hand to someone and know it was done correctly.

---

## SSR (what it is, when to use it)

SSR = **Server-Side Rendering**.

In plain terms:
- Without SSR: the browser downloads JS, then the app “draws itself.”
- With SSR: a server pre-builds the first HTML so the page shows content faster; Angular then “takes over” in the browser.

Pros:
- faster first load for slow devices
- better SEO for public pages

Cons:
- more complexity (server + browser rendering)
- more deployment complexity

Rule of thumb:
- internal apps behind login: SSR is usually not worth the extra complexity
- public marketing/SEO pages: SSR can be worth it

---

## What this system can and cannot do

It *can*:
- ask questions
- propose correct commands (so the user doesn’t need to know them)
- run commands only after the user approves
- hand off to specialist prompts by instructing the user to run `/next-step`

It *cannot*:
- silently run commands without approval
- truly “auto-switch agents” without the user running the next prompt

That’s normal. The goal is to reduce cognitive load while keeping the user in control.
