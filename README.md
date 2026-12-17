# CSE3101Lab – Django Todo Application

A simple CRUD Todo application built with Django and PostgreSQL.

## Features
- Create, list, view, edit and delete tasks.
- Mark tasks complete or incomplete.
- Optional task descriptions.
- Server-side validation and CSRF protection.
- PostgreSQL persistence through Django ORM and migrations.

## Setup
1. Install Python 3 and PostgreSQL.
2. Create a database and user:
   `CREATE DATABASE todo_db;`
   `CREATE USER todo_user WITH PASSWORD 'change-this-password';`
   Connect to todo_db and run `GRANT ALL ON SCHEMA public TO todo_user;`
3. Create and activate a virtual environment.
4. Install dependencies: `pip install -r requirements.txt`
5. Set environment variables DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT and DJANGO_SECRET_KEY. Defaults are provided for local development.
6. Run:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py check
   python manage.py runserver
   ```
7. Visit http://127.0.0.1:8000/tasks/

## Security
- Django ORM uses parameterized queries.
- ModelForm performs server-side validation.
- Django templates autoescape variable output.
- All state-changing forms use POST and CSRF tokens.
- Do not commit real credentials or .env files. Set DEBUG=0 and a strong secret key in production.
