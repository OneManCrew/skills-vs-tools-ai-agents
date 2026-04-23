---
name: code-review
description: >
  Review code changes for quality, security, and correctness.
  Triggers on: review, PR review, code review, check my code,
  look at this diff, review changes.
allowed-tools: Read Grep Glob
---

## Review Process

1. **Understand the scope**: Read the diff or changed files
2. **Check for bugs**: Logic errors, off-by-one, null handling
3. **Check for security**: SQL injection, XSS, exposed secrets, unsafe eval
4. **Check for performance**: N+1 queries, unnecessary re-renders, memory leaks
5. **Check for tests**: Are new code paths tested? Are edge cases covered?
6. **Check for style**: Does it follow the project conventions in AGENTS.md?

## Output Format

For each finding, report:
- **File and line**: exact location
- **Severity**: Critical / Warning / Suggestion
- **Issue**: what's wrong
- **Fix**: how to fix it

## Stop Conditions
- If you find a Critical issue, flag it immediately
- If the diff is larger than 500 lines, ask the user which files to focus on

## Success Criteria
- All critical and warning issues are identified
- Each finding has a clear, actionable fix
- No false positives — verify each finding before reporting
