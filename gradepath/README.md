# GradePath
    python -m venv venv
    venv\Scripts\activate          # Linux/Mac: source venv/bin/activate
    pip install -r requirements.txt
    python manage.py makemigrations home
    python manage.py migrate
    python manage.py test
    python manage.py runserver
CSV columns: semester,name,credits,grade

## Free hosting (PythonAnywhere)
Upload the code, install requirements in a virtualenv, run the migrations and `collectstatic`,
add a web app with "Manual configuration", and point its WSGI file to core.settings.
Set DEBUG=0, SECRET_KEY and ALLOWED_HOSTS=yourname.pythonanywhere.com in that WSGI file
(export the same variables in the console). Map /static/ to the staticfiles folder.
