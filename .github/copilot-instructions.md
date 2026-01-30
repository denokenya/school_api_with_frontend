# School Management REST API - Copilot Instructions

This is a Django REST API for managing school resources including teachers, courses, students, and enrollments.

## Project Overview
- **Framework**: Django + Django REST Framework
- **Database**: SQLite
- **Python Version**: 3.8+

## Key Components
- Models: Teacher, Course, Student, Enrollment
- ViewSets: CRUD operations and custom actions
- Serializers: Data validation and representation
- Admin Interface: Django admin for management

## Common Tasks

### Running the Server
```bash
python manage.py runserver
```

### Creating Database Tables
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Admin User
```bash
python manage.py createsuperuser
```

### Running Tests
```bash
python manage.py test
```

## API Structure
- All endpoints are under `/api/`
- Default pagination: 10 items per page
- Full CRUD support for all resources
- Custom actions for relationships (e.g., teacher courses, student enrollments)
