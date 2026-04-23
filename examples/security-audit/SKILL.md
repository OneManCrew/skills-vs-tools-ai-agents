---
name: security-audit
description: >
  Perform a security audit on code changes or the full codebase.
  Triggers on: security review, audit, vulnerability check,
  security scan, check for security issues.
context: fork
allowed-tools: Read Grep Glob
---

## Audit Checklist

### Authentication & Authorization
- [ ] Are all routes properly authenticated?
- [ ] Are authorization checks in place for protected resources?
- [ ] Are JWT tokens validated correctly?
- [ ] Are sessions properly invalidated on logout?

### Input Validation
- [ ] Is all user input sanitized?
- [ ] Are SQL queries parameterized (no string concatenation)?
- [ ] Is file upload validated (type, size, content)?
- [ ] Are redirects validated against a whitelist?

### Secrets & Configuration
- [ ] No hardcoded API keys, passwords, or tokens?
- [ ] Are `.env` files in `.gitignore`?
- [ ] Are secrets loaded from environment variables?
- [ ] No secrets in logs or error messages?

### Dependencies
- [ ] Run `npm audit` and report findings
- [ ] Check for known vulnerable packages
- [ ] Are dependencies pinned to specific versions?

## Output
Report findings in a table with: Severity, Location, Issue, Recommendation

## Stop Conditions
- If you find a critical vulnerability, report it immediately
- Do not attempt to fix vulnerabilities automatically — report only
