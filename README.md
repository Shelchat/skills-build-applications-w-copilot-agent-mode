# Copilot Agent Factory (Angular)

This repo is a **prompt-file based factory** for creating a branded Angular app using **VS Code Copilot Chat in Agent mode**.

The goal: a teammate can type a slash command like `/09-angular-preflight` and be guided step-by-step (answer questions, approve commands) without needing to know the underlying CLI commands.

## Start

Read: [FACTORY_START_HERE.md](FACTORY_START_HERE.md)

## Prompt sequence

These prompt files live in [.github/prompts](.github/prompts):

- `/09-angular-preflight`
- `/10-angular-orchestrator`
- `/11-angular-deps-installer`
- `/13-angular-requirements-ui`
- `/40-angular-build-test-serve`

## Company branding inputs

Edit this mapping file to set brand guide + CDN URLs:

- [config/brand-assets.example.json](config/brand-assets.example.json)

## Full guide

See: [USAGE_GUIDE.md](USAGE_GUIDE.md)

