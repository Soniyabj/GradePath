# GradePath

GradePath is a Django academic-progress application with CGPA/SGPA calculations,
semester subject management, target planning, CSV tools, charts, and a
CGPA-to-percentage converter.

The Django project is in [gradepath/](gradepath/). See
[gradepath/README.md](gradepath/README.md) for setup, features, CSV format,
testing, and deployment instructions.

## Repository layout

- `gradepath/manage.py` - Django command entry point
- `gradepath/core/` - project settings and top-level URLs
- `gradepath/home/` - application models, views, forms, templates, services, and tests

## Quick start

```powershell
cd gradepath
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.
