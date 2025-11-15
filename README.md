# News Website (Django)

A simple Django news website. It includes a `main` app with news and category models, templates for listing and viewing news, and sample static/media assets.

Quick usage

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Apply migrations and create a superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```powershell
python manage.py runserver
```

5. Open http://127.0.0.1:8000/ in your browser. Use the admin at `/admin/` to manage news and categories.

Project layout (short)

- `manage.py` — Django CLI
- `config/` — Django project settings and entry points
- `main/` — app with models, views, templates, and migrations
- `templates/` — base templates and includes
- `static/` — static assets
- `media/` — sample uploaded images
- `db.sqlite3` — local database file

That's it — a compact README focused on what the project is and how to run it locally.
