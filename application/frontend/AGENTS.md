# Frontend AGENTS.md

Extends `../AGENTS.md`. Rules here win for files under `frontend/`.

## Setup and commands
There is no separate frontend toolchain. Set up as in `../backend/AGENTS.md` and run commands
from `backend/`.

| Task | Command |
|---|---|
| Run | `python manage.py runserver` |
| Test | `pytest` |
| Collect static files | `python manage.py collectstatic --noinput` |

## Layout
```
frontend/
  templates/
    base.html          page shell and blocks
    components/        shared partials used with {% include %}
    <app>/             pages for one app
  static/
    css/tokens.css     colours, spacing, type, motion
    css/               other styles
    js/                small ES modules
```

## Code style
- Pages extend `base.html`; repeated markup becomes a partial.
- No business logic or queries in templates. Prepare data in the view or selector.
- Build links with `{% url %}` and asset paths with `{% static %}`.
- Every POST form has `{% csrf_token %}`; redirect after a successful POST.
- Core flows work without JavaScript; scripts only enhance them.
- Use CSS custom properties from `tokens.css`. No one-off hex values or inline styles.
- No inline scripts or `on*` attributes.

## Testing
- pytest with pytest-django, test first. Tests live with the app in `backend/apps/<domain>/tests/`.
- Assert status, template used, visible content, form errors and redirects.

## Boundaries
- **Ask first:** adding HTMX, Alpine, a CSS framework, a Node toolchain or a global token change.
- **Never:** `|safe`, `mark_safe` or `autoescape off` on unsanitised content; secrets in templates
  or static files; removing focus outlines without a visible replacement.
