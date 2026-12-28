# GradePath

GradePath is a Django CGPA and academic-progress application for students. It supports
user accounts, private subject records, SGPA/CGPA calculations, semester summaries,
target planning, CSV import/export, charts, printing, and a CGPA-to-percentage converter.

## Features

- Register, log in, and log out
- Add, edit, and delete subjects for semesters 1-8
- Calculate SGPA, overall CGPA, percentage, credits, and backlogs
- View semester and CGPA trends with Chart.js
- Plan the average SGPA required to reach a target
- Convert CGPA to percentage using a standard or configurable offset rule
- Import and export subject data as CSV
- Print/save the dashboard as PDF
- Responsive dashboard styling

## Requirements

- Python 3.12 or newer
- Django 5.0-5.2

## Local setup

From the repository's `gradepath` project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations home
python manage.py migrate
python manage.py test
python manage.py runserver
```

If PowerShell blocks virtual-environment activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Open http://127.0.0.1:8000/. The Django admin is at
http://127.0.0.1:8000/admin/.

## Percentage conversion

The dashboard includes a CGPA-to-percentage calculator. The standard rule is:

```text
percentage = (CGPA - offset) * 10
```

The project currently provides standard (0.0 offset) and VTU-style (0.75 offset)
options. Confirm the formula and grade-point values against your institution's
regulations before relying on the result.

## CSV format

```csv
semester,name,credits,grade
1,Mathematics,4,O
1,Physics,4,A
```

Supported semesters are 1-8 and grades are defined in `core/settings.py`.

## Testing

```powershell
python manage.py test
```

## Free PythonAnywhere hosting

- Create a free PythonAnywhere account.
- Upload or clone this project.
- Create a virtual environment and install `requirements.txt`.
- Set private `SECRET_KEY`, `DEBUG=0`, and the PythonAnywhere hostname in
  `ALLOWED_HOSTS`.
- Run `python manage.py migrate` and `python manage.py collectstatic`.
- Configure the web app's WSGI file and `/static/` mapping.
- Reload the web app.

Never commit `.venv/`, `db.sqlite3`, `staticfiles/`, `.env`, or a real secret key.
