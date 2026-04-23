---
name: database-migration
description: >
  Use when creating, modifying, or reviewing database migrations.
  Triggers on: new migration files, schema changes, Drizzle ORM
  modifications, database column additions or removals, index changes.
---

## Before Creating a Migration
1. Read the current schema in `src/db/schema.ts`
2. Check existing migrations in `src/db/migrations/` for naming conventions
3. Verify no pending migrations exist: run `pnpm db:status`

## Creating the Migration
1. Modify the schema in `src/db/schema.ts` first
2. Generate the migration: `pnpm db:generate`
3. Never write migration SQL by hand — always use the generator
4. Review the generated SQL for correctness

## After Creating a Migration
1. Run `pnpm db:migrate` on the dev database
2. Run integration tests: `pnpm test:integration`
3. If tests fail, do NOT modify the migration file — drop and regenerate

## Naming Convention
- Format: `NNNN_descriptive_name.sql`
- Examples: `0042_add_user_preferences.sql`, `0043_create_audit_log_table.sql`

## Hard Rules
- Never modify an existing migration file that has been committed
- Never delete a migration file
- Always test migrations against a fresh database: `pnpm db:reset && pnpm db:migrate`

## Stop Conditions
- If the migration affects more than 3 tables, ask the user to confirm
- If a migration would drop a column with data, STOP and warn the user
