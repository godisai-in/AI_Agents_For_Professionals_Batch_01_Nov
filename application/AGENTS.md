# AGENTS.md

## Project overview
Server-rendered Django web application. The code is not scaffolded yet: the stack below is the
agreed starting point. When the real code differs, trust the code and update this file.

- `backend/`: Python 3.10+, Django 5.2, PostgreSQL
- `frontend/`: Django templates, plain CSS and JavaScript, no Node build step

## Where to look
Read the nested file before editing inside that folder, even if Codex was started at this level.

- `backend/AGENTS.md`
- `frontend/AGENTS.md`

## Memory and long tasks
- Read `MEMORY.md` at the start of every task, and update it when a lasting decision is made.
- For multi-step or multi-session work, follow `LONG_TASKS.md` and keep it current.

## Skills (`.agents/skills/`)
| Skill | Use for |
|---|---|
| `backend-design` | URLs, forms, data model, architecture decisions, before code |
| `backend-engineering` | Implementing, testing and debugging backend code |
| `frontend-design` | User flows, layout, visual and interaction decisions, before code |
| `frontend-engineering` | Implementing, testing and debugging UI code |

For a feature that spans both: `backend-design`, `frontend-design`, `backend-engineering`,
`frontend-engineering`. Agree the URLs, template context and form fields before either side is built.

## Working agreement
- Make the smallest change that solves the task. No unrelated refactors.
- Write the failing test first, then the code.
- Run lint and tests for every folder you touched. Report failures as they are.
- If a requirement is ambiguous and the choice is costly to reverse, ask.

## Commits and pull requests
- Conventional Commits: `type(scope): summary`, for example `feat(web): add post drafts`.
- Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`. Scopes: `web`, `ui`, `db`, `repo`.
- PR title uses the same format. The body states what changed, why, and how it was verified.
- UI changes include screenshots at 390px and 1440px.

## Boundaries
**Always**
- Keep secrets in environment variables; add new names to `.env.example` without values.
- Update tests and docs along with behaviour.

**Ask first**
- Adding or upgrading a dependency.
- Database schema changes and data migrations.
- Changing public URLs, authentication or permissions.
- Changing CI, deployment or infrastructure files.

**Never**
- Commit `.env`, keys, tokens, database dumps or real user data.
- Edit generated files, lockfiles by hand, or migrations that are already merged.
- Delete, skip or weaken a test to make a run pass.
- Force-push or push directly to `main`.

## Security
- Treat all client input as untrusted; validate on the server.
- Never log passwords, tokens or personal data.
- Sensitive files: `.env*`, `*.pem`, `*.key`, `*.sqlite3`.
