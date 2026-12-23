# Django CRUD Operations Project

## Project Overview
This project demonstrates CRUD (Create, Read, Update, Delete) operations using Python Django and PostgreSQL.

It allows users to create, view, update and delete student records through an HTML interface.

## Technologies Used
- Python
- Django
- PostgreSQL
- HTML
- Bootstrap
- Django ORM

## Project Features

### 1. Create
- Add new student records.
- Accept data through an HTML registration form.
- Store records in the PostgreSQL database.

### 2. Retrieve (Read)
- Display all student records.
- Fetch data using Django ORM.
- Display records in an HTML table.

### 3. Update
- Select a student record using its ID.
- Edit existing student details.
- Save updated information to the database.

### 4. Delete
- Delete student records using their ID.
- Redirect to the student records page after deletion.

## Project Structure

```text
project/
│
├── crud_app/
│   ├── migrations/
│   ├── templates/
│   │   ├── create_emp.html
│   │   ├── retrieve.html
│   │   └── update.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── project/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
└── requirements.txt
```

## Installation and Setup

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Django

```bash
pip install django
```

### Step 4: Create Django Project

```bash
django-admin startproject project
```

### Step 5: Create Django App

```bash
python manage.py startapp crud_app
```

Add `crud_app` to `INSTALLED_APPS` in `settings.py`.

### Step 6: Configure PostgreSQL

Create a database in PostgreSQL and configure the database settings in `settings.py`.

### Step 7: Create Database Model

Define the student table in `models.py` using Django models.

### Step 8: Perform Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 9: Run the Project

```bash
python manage.py runserver
```

Open the following URL:

```text
http://127.0.0.1:8000/
```

## Django ORM Operations

| Operation | Django ORM Method |
|---|---|
| Create | `objects.create()` |
| Retrieve All | `objects.all()` |
| Retrieve Specific | `objects.get()` / `objects.filter()` |
| Update | `objects.filter().update()` |
| Delete | `objects.filter().delete()` |

## Learning Outcomes

- Understanding Django project and app structure.
- Working with Django Models and Views.
- Connecting Django with PostgreSQL.
- Understanding Django ORM.
- Implementing complete CRUD functionality.
- Handling HTML forms and POST requests.

## Author

**Sakshi Anil Sanas**
