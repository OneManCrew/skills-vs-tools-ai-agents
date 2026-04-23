---
name: deploy
description: >
  Deploy the application to production or staging environments.
  Triggers on: deploy, ship, release, push to prod, go live.
disable-model-invocation: true
---

## Pre-Deploy Checks
1. Ensure you are on the `main` branch: `git branch --show-current`
2. Pull latest: `git pull origin main`
3. Run test suite: `pnpm test`
4. Run type check: `pnpm typecheck`
5. Run linter: `pnpm lint`
6. If ANY check fails → STOP and report the error. Do not proceed.

## Build
1. Clean previous build: `rm -rf .next`
2. Build production: `pnpm build`
3. If build fails → STOP and report the error

## Deploy
1. Tag the release: `git tag -a v$(date +%Y%m%d.%H%M) -m "Release"`
2. Push tags: `git push origin main --tags`
3. Wait for CI/CD pipeline to complete
4. Verify at: https://staging.example.com

## Post-Deploy
1. Run smoke tests against production
2. Check for console errors in the browser
3. Report: deployed version, URL, and any warnings

## Recovery
- If deployment fails, do NOT retry automatically
- Report the failure and ask the user for next steps
