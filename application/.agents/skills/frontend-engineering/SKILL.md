---
name: frontend-engineering
description: Implement, test, debug and refactor Django template, CSS and JavaScript UI code. Use when building pages, partials, forms, static assets or UI tests, or fixing UI bugs and performance. Not for open UX or visual questions; use frontend-design first.
---

# Frontend engineering

Read `frontend/AGENTS.md` first for commands, layout and boundaries.

## Workflow
1. Read the related templates and reuse existing partials and tokens.
2. Confirm the design and the template context and form fields. If either is undefined, use the design skill for it.
3. Write a failing test for the user-visible behaviour.
4. Build: template, partials, styles, then JavaScript only if needed. Ask the backend for missing context.
5. Handle empty, error, success and no-permission states.
6. Run the tests, and `collectstatic` if static files changed.
7. If a browser is available, check 390px and 1440px, keyboard use and the console. If not, say so.

## Debugging
Reproduce, find the root cause, add a test, then fix. Do not hide it with a timeout or `!important`.

## Checklist
- [ ] Semantic HTML before ARIA.
- [ ] Keyboard and focus behaviour work, including dialogs.
- [ ] Forms keep entered values and show field and non-field errors.
- [ ] Success messages use the Django messages framework.
- [ ] The page works with JavaScript disabled.
- [ ] Lists are paginated.
- [ ] User content stays auto-escaped.
- [ ] Optimise only after measuring.
