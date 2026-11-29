# Northstar account app

This Django application supports email registration, sign-in, and sign-out. Passwords are stored as Django password hashes, and authenticated sessions use Django's built-in session framework.

## Run locally

From `backend/`, set a secret key and start the server:

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` to sign in or create an account. SQLite is used by default for local development. To use PostgreSQL, set `DB_ENGINE=postgresql` and the `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` environment variables; install the PostgreSQL driver in that environment.

## Verify

From `backend/`, run `python manage.py test` and `ruff check .` when those development tools are installed.
