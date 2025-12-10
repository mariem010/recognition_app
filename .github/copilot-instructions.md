<!-- Copilot / AI agent instructions for recognition_app -->
# Project overview

- **Type:** Django web application (generated with Django 6.0).
- **Root project module:** `myproject` (contains `settings.py`, `urls.py`, `wsgi.py`).
- **Primary app:** `blog` (registered in `myproject/settings.py`).
- **DB:** SQLite file at project root: `db.sqlite3` (configured in `myproject/settings.py`).

# Big picture (what an agent needs to know)

- The project is a minimal Django site where `myproject/urls.py` delegates the root URL to the `blog` app using `include('blog.urls')`.
- Most application logic should live inside `blog/` (views, models, templates). At present `blog/views.py` contains a simple `home` view and `blog/models.py` is empty.
- Be cautious: `blog/urls.py` currently contains an incorrect/recursive include (it includes itself). Treat this as a potential bug — propose a fix that creates `urlpatterns` with local routes rather than re-including `blog.urls`.

# Typical developer workflows (commands)

- Run dev server: `python manage.py runserver`
- Create and apply migrations: `python manage.py makemigrations` then `python manage.py migrate`
- Run test suite: `python manage.py test`
- Create admin user: `python manage.py createsuperuser`

Note: There is no `requirements.txt` in the repo. Check the developer's environment for a virtualenv and the installed Django version (settings header indicates Django 6.0). Avoid adding assumptions about package managers unless the user requests them.

# Project-specific conventions and gotchas

- Files contain short inline comments in French — be mindful of messaging copy and keep language consistent when adding user-visible text.
- `TEMPLATES['DIRS']` is empty and `APP_DIRS` is `True` — place templates in `blog/templates/<app>/...` when adding pages.
- Static handling is default Django (`STATIC_URL = 'static/'`). No staticfiles build pipeline present.
- Secret management: `SECRET_KEY` is present in `myproject/settings.py` (insecure for production). Do not publish a replacement secret in PRs; recommend switching to environment variables if making production changes.

# Integration points and testing guidance

- Database: `db.sqlite3` stores local data — tests will create/flush test DBs using Django test runner.
- Admin: `django.contrib.admin` is enabled. Changes that add models should register them in `blog/admin.py` to appear in the admin UI.
- URLs: Fixes to `blog/urls.py` should be followed by starting the dev server and hitting `/` to confirm the home view renders.

# Examples and patterns to follow

- Add a new view: create a function or class-based view in `blog/views.py`, reference it in `blog/urls.py`, and add templates under `blog/templates/blog/`.
- Add models: modify `blog/models.py`, run `makemigrations` and `migrate`, and register models in `blog/admin.py`.
- When changing settings, update `myproject/settings.py` and mention any required environment variables in the PR description.

# Guidance for pull requests from AI agents

- Explain changes succinctly and point to modified files (`blog/urls.py`, `blog/views.py`, `myproject/settings.py`, etc.).
- If suggesting a fix (for example to `blog/urls.py`), include a small runnable patch and a brief manual test: commands to run and expected output (e.g., `python manage.py runserver` then visit `http://127.0.0.1:8000/` and expect the blog home HTML).
- Avoid committing secrets or hard-coded credentials. If a required change affects configuration, prefer a change that reads from environment variables with a clear README note.

# Where to look first (key files)

- `myproject/settings.py` — DB, apps, templates, debug and secret handling.
- `myproject/urls.py` — root URL routing to the `blog` app.
- `blog/views.py`, `blog/urls.py`, `blog/models.py`, `blog/admin.py` — primary app surface.
- `manage.py` — standard Django entrypoint for runserver/tests/migrations.

If anything in the instructions is unclear or you want the agent to include automated fixes for the `blog/urls.py` recursion, say so and I will iterate the doc and propose a safe patch.
