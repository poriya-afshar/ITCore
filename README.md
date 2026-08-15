Project — Quick Start

This is a Django website containing apps: blog, contact, core, portfolio, and services.

Requirements
- Python 3.11+ (recommended)
- virtualenv (recommended)

Local setup
1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

2. Install dependencies:

```powershell
.venv\\Scripts\\python -m pip install -r requirements.txt
```

3. Run migrations and start the development server:

```powershell
.venv\\Scripts\\python manage.py migrate
.venv\\Scripts\\python manage.py runserver
```

Running tests

```powershell
.venv\\Scripts\\python manage.py test --verbosity=2
```

Preparing for production
- Set environment variables on the server: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and `DJANGO_ALLOWED_HOSTS`.
- If using Postgres, set: `DJANGO_DB=postgres`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`.
- Collect static files before serving:

```powershell
.venv\\Scripts\\python manage.py collectstatic --noinput
```