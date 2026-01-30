# School Management REST API

A Django REST API for managing a school with teachers, courses, students, and enrollments.

## Features

- **Teachers**: Manage teacher information and view their courses
- **Courses**: Create and manage courses with capacity limits
- **Students**: Manage student records and track enrollments
- **Enrollments**: Register students in courses with capacity checking

## Setup Instructions

### 1. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Teachers
- `GET /api/teachers/` - List all teachers
- `POST /api/teachers/` - Create a new teacher
- `GET /api/teachers/{id}/` - Get teacher details
- `PUT /api/teachers/{id}/` - Update teacher
- `DELETE /api/teachers/{id}/` - Delete teacher
- `GET /api/teachers/{id}/courses/` - Get courses taught by teacher

### Courses
- `GET /api/courses/` - List all courses
- `POST /api/courses/` - Create a new course
- `GET /api/courses/{id}/` - Get course details
- `PUT /api/courses/{id}/` - Update course
- `DELETE /api/courses/{id}/` - Delete course
- `GET /api/courses/{id}/students/` - Get enrolled students
- `GET /api/courses/{id}/available_seats/` - Check available seats

### Students
- `GET /api/students/` - List all students
- `POST /api/students/` - Create a new student
- `GET /api/students/{id}/` - Get student details
- `PUT /api/students/{id}/` - Update student
- `DELETE /api/students/{id}/` - Delete student
- `GET /api/students/{id}/enrollments/` - Get student enrollments

### Enrollments
- `GET /api/enrollments/` - List all enrollments
- `POST /api/enrollments/` - Enroll student in course
- `GET /api/enrollments/{id}/` - Get enrollment details
- `DELETE /api/enrollments/{id}/` - Remove enrollment

## Admin Interface

Access the Django admin at `http://localhost:8000/admin/` with your superuser credentials.
