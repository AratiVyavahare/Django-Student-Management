# Django Student Management System

## Project Description
The Django Student Management System is a web-based application developed using Python and Django. It allows users to manage student information, departments, and student records.

## Live Website
https://django-student-management-9ysz.onrender.com

## Features
- User registration and login
- Student management (Add, View, Update, Delete)
- Department management
- Student photo upload
- Form validation
- Django Admin panel
- REST API using Django REST Framework
- JWT authentication
- API filtering, searching, and pagination
- Secure production deployment

## Technologies Used
- Python
- Django
- Django REST Framework
- MySQL (local development)
- PostgreSQL (production database)
- HTML
- CSS
- Bootstrap (if used)
- Git and GitHub
- Render

## Project Structure
- `App1/` – Application files, models, views, forms, serializers
- `Project1/` – Main project settings and URL configuration
- `templates/` – HTML templates
- `static/` – CSS and static files
- `media/` – Uploaded student photos
- `manage.py` – Django management utility
- `requirements.txt` – Python dependencies

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/AratiVyavahare/Django-Student-Management.git
   ```

2. Open the project folder:
   ```bash
   cd Django-Student-Management
   ```

3. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment on Windows:
   ```bash
   .venv\Scripts\activate
   ```

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

6. Configure environment variables in a `.env` file.

7. Apply migrations:
   ```bash
   python manage.py migrate
   ```

8. Start the development server:
   ```bash
   python manage.py runserver
   ```

9. Open:
   `http://127.0.0.1:8000/`

## Database Backup
The production PostgreSQL database can be backed up using PostgreSQL's `pg_dump` utility.

## Deployment
The application is deployed on Render.

## Author
Developed as a Django learning and development project.