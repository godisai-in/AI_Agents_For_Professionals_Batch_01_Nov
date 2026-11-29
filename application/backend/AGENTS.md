# Backend AGENTS.md

Extends `../AGENTS.md`. Rules here win for files under `backend/`.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
python manage.py migrate
```

## Commands
Run from `backend/`. If one is not configured yet, say so instead of claiming it passed.

| Task | Command |
|---|---|
| Run | `python manage.py runserver` |
| Format | `ruff format .` |
| Lint | `ruff check .` |
| Test | `pytest` |
| One test | `pytest path/to/test_file.py::test_name` |
| Coverage | `pytest --cov=. --cov-report=term-missing` |
| New migration | `python manage.py makemigrations` |
| Missing migrations | `python manage.py makemigrations --check --dry-run` |

## Layout
```
backend/
  config/            settings, root urls, wsgi/asgi
  apps/<domain>/
    models.py        data and constraints
    forms.py         input validation
    urls.py          namespaced routes
    views.py         HTTP only: auth, validate, call, render or redirect
    services.py      writes and business rules
    selectors.py     reads and query optimisation
    tests/
```

Templates and static files live in `../frontend/`. Point `TEMPLATES["DIRS"]` and
`STATICFILES_DIRS` there.

## Code style
- Type-hint public functions.
- Keep views thin; business rules live in `services.py`.
- Replace long `if/elif` chains with small functions in a dispatch mapping.
- Catch specific exceptions. Never `except: pass`.

## Testing
- pytest with pytest-django, test first. Tests live in `apps/<domain>/tests/`.
- Target 80% line coverage on changed code.
- Use a real test database and a real test queue. Do not mock either one.
- Mock only third-party network calls.

## Boundaries
- **Ask first:** new app, new background job, schema change, new external service.
- **Never:** raw SQL built by string formatting; `DEBUG=True` or a literal `SECRET_KEY` in
  deployable settings; `csrf_exempt` without a stated reason.
