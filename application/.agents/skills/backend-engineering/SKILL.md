---
name: backend-engineering
description: Implement, test, debug and refactor Django backend code. Use when changing models, forms, URLs, views, services, migrations, background jobs or backend tests. Not for open architecture questions; use backend-design first.
---

# Backend engineering

Read `backend/AGENTS.md` first for commands, layout and boundaries.

## Workflow
1. Read the code around the change and follow its patterns.
2. Confirm the contract. If it is undefined or changing, use `backend-design`.
3. Write a failing test for the behaviour, including one permission and one invalid-input case.
4. Implement: model, then service or selector, then form, view, URL.
5. Run format, lint, tests and the missing-migration check.
6. Report what changed, what was run, and what was not verified.

## Debugging
Reproduce with a failing test, find the root cause, fix it, keep the test. Do not patch symptoms.

## Checklist
- [ ] Permissions are checked per object, not only per view.
- [ ] Input is validated in a form.
- [ ] Lists are paginated.
- [ ] No N+1 queries (`select_related` / `prefetch_related`).
- [ ] Multi-step writes use `transaction.atomic`.
- [ ] Jobs are queued with `transaction.on_commit` and are safe to retry.
- [ ] External calls have timeouts.
- [ ] Migrations are reversible and safe on a populated table.
- [ ] Logs carry context and no secrets or personal data.
