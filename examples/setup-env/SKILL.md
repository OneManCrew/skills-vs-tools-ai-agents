---
name: setup-env
description: >
  Set up the development environment for a new contributor.
  Triggers on: setup, onboarding, new developer, getting started,
  first time setup, install dependencies.
disable-model-invocation: true
---

## Setup Steps

1. Run the environment checker: `bash ${CLAUDE_SKILL_DIR}/scripts/check-env.sh`
2. If any checks fail, help the user fix them before proceeding
3. Install dependencies: `pnpm install`
4. Set up the database: `pnpm db:setup`
5. Copy environment template: `cp .env.example .env.local`
6. Ask the user to fill in their API keys in `.env.local`
7. Run the dev server: `pnpm dev`
8. Verify at http://localhost:3000

## Stop Conditions
- If Node.js version is below 20, stop and help the user upgrade
- If Docker is not running, stop and instruct the user to start it
- Never auto-fill API keys — always ask the user

## Success Criteria
- All environment checks pass
- Dependencies installed without errors
- Dev server starts and responds at localhost:3000
