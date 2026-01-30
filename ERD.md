# School Management System - Entity Relationship Diagram (ERD)

## Database Schema Overview

The School Management System database consists of 5 main entities with relationships facilitating school resource management and payment processing.

---

## Mermaid ERD

```mermaid
erDiagram
    TEACHER ||--o{ COURSE : teaches
    TEACHER {
        bigint id PK
        string first_name
        string last_name
        string email UK "unique"
        string phone
        string subject
        date hire_date
    }

    COURSE ||--o{ ENROLLMENT : contains
    COURSE {
        bigint id PK
        string code UK "unique"
        string name
        text description
        int credits
        bigint teacher_id FK "nullable"
        int capacity
    }

    STUDENT ||--o{ ENROLLMENT : "is enrolled in"
    STUDENT {
        bigint id PK
        string first_name
        string last_name
        string email UK "unique"
        string phone
        date enrollment_date
        string grade_level
    }

    ENROLLMENT {
        bigint id PK
        bigint student_id FK
        bigint course_id FK
        datetime enrollment_date
        string grade
    }

    USER ||--o{ PAYMENT : initiates
    USER {
        int id PK
        string username
        string email
        string password
        boolean is_staff
        boolean is_active
    }

    PAYMENT {
        bigint id PK
        bigint user_id FK "nullable"
        string phone
        decimal amount
        string status
        string checkout_request_id
        datetime created_at
    }
```

---

## Entity Descriptions

### TEACHER
**Purpose**: Store information about instructors.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | BigInt | PK, Auto | Primary Key |
| first_name | CharField(100) | NOT NULL | Teacher's first name |
| last_name | CharField(100) | NOT NULL | Teacher's last name |
| email | EmailField | UNIQUE, NOT NULL | Email address (unique) |
| phone | CharField(15) | Nullable | Contact number |
| subject | CharField(100) | NOT NULL | Subject taught |
| hire_date | DateField | NOT NULL | Date of hire |

**Relationships**:
- One Teacher → Many Courses (1:N)
- Related name: `courses`

---

### COURSE
**Purpose**: Store course information and curriculum details.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | BigInt | PK, Auto | Primary Key |
| code | CharField(10) | UNIQUE, NOT NULL | Course code (e.g., "CS101") |
| name | CharField(200) | NOT NULL | Course name |
| description | TextField | Nullable | Course description |
| credits | IntegerField | NOT NULL | Credit hours |
| teacher_id | BigInt | FK, Nullable | References TEACHER.id |
| capacity | IntegerField | NOT NULL | Maximum enrolled students |

**Relationships**:
- Many Course ← One Teacher (N:1)
- Many Course → Many Student (via ENROLLMENT, N:M)
- Related name: `enrollments`

---

### STUDENT
**Purpose**: Store student profile and enrollment information.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | BigInt | PK, Auto | Primary Key |
| first_name | CharField(100) | NOT NULL | Student's first name |
| last_name | CharField(100) | NOT NULL | Student's last name |
| email | EmailField | UNIQUE, NOT NULL | Email address (unique) |
| phone | CharField(15) | Nullable | Contact number |
| enrollment_date | DateField | Auto (now) | Initial enrollment date |
| grade_level | CharField(10) | NOT NULL | Grade/Level (e.g., "100", "200") |

**Relationships**:
- One Student → Many Enrollments (1:N)
- Related name: `enrollments`

---

### ENROLLMENT
**Purpose**: Junction table linking Students to Courses (Many-to-Many).

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | BigInt | PK, Auto | Primary Key |
| student_id | BigInt | FK, NOT NULL | References STUDENT.id (CASCADE delete) |
| course_id | BigInt | FK, NOT NULL | References COURSE.id (CASCADE delete) |
| enrollment_date | DateTimeField | Auto (now) | Enrollment timestamp |
| grade | CharField(2) | Nullable | Final grade (A, B, C, D, F, etc.) |

**Constraints**:
- UNIQUE_TOGETHER: (student_id, course_id) — prevents duplicate enrollments
- Ordering: `-enrollment_date` (newest first)

**Relationships**:
- Many Enrollment ← One Student (N:1)
- Many Enrollment ← One Course (N:1)

---

### USER
**Purpose**: Django built-in User model for authentication and authorization.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | IntegerField | PK, Auto | Primary Key |
| username | CharField(150) | UNIQUE, NOT NULL | Login username |
| email | EmailField | Nullable | User email |
| password | CharField | NOT NULL | Hashed password |
| is_staff | BooleanField | Default: False | Staff status |
| is_active | BooleanField | Default: True | Account active |

**Relationships**:
- One User → Many Payments (1:N)
- Related to: `Payment.user`

---

### PAYMENT
**Purpose**: Track M-Pesa payment attempts and transaction details.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | BigInt | PK, Auto | Primary Key |
| user_id | BigInt | FK, Nullable | References User.id (SET_NULL) |
| phone | CharField(32) | NOT NULL | Phone number (7XXXXXXXX or +2547XXXXXXXX) |
| amount | DecimalField(10,2) | NOT NULL | Transaction amount in KES |
| status | CharField(16) | NOT NULL | One of: initiated, success, failed |
| checkout_request_id | CharField(128) | Nullable | M-Pesa STK push request ID |
| created_at | DateTimeField | Auto (now) | Timestamp of creation |

**Constraints**:
- Ordering: `-created_at` (newest first)
- Status choices: `initiated`, `success`, `failed`

**Relationships**:
- Many Payment ← One User (N:1)

---

## Relationship Summary

| From | To | Type | Cardinality | Notes |
|------|----|----|-----|-------|
| TEACHER | COURSE | teaches | 1:N | One teacher may teach many courses |
| STUDENT | ENROLLMENT | enrolls | 1:N | One student may have many enrollments |
| COURSE | ENROLLMENT | contains | 1:N | One course may have many enrollments |
| USER | PAYMENT | initiates | 1:N | One user may initiate many payments |
| TEACHER | — | — | — | No dependencies; can exist independently |
| STUDENT | — | — | — | Independent entity (enrollments are optional) |

---

## Key Design Decisions

1. **BigAutoField for Primary Keys**: All app entities use `BigAutoField` (64-bit) for scalability.

2. **Unique Email Fields**: Both `Teacher` and `Student` emails are unique to prevent duplicates and enable login.

3. **Soft Integrity on Teacher FK**: `Course.teacher` uses `SET_NULL` on delete, allowing courses to exist without a teacher assignment (curriculum can be preserved).

4. **Cascade Delete on Enrollments**: Deleting a `Student` or `Course` cascades to `Enrollment` records (clean data removal).

5. **Unique Enrollment Constraint**: `UNIQUE_TOGETHER(student, course)` prevents enrolling a student twice in the same course.

6. **Flexible Payment User**: `Payment.user` is nullable to support guest or system-initiated transactions.

7. **Status Enum on Payments**: Restricted choices (`initiated`, `success`, `failed`) ensure data consistency.

---

## Sample Queries

### Find all courses taught by a teacher
```sql
SELECT * FROM api_course WHERE teacher_id = <teacher_id>;
```

### Get all students enrolled in a course
```sql
SELECT s.* FROM api_student s
JOIN api_enrollment e ON s.id = e.student_id
WHERE e.course_id = <course_id>;
```

### Get a student's enrollments with course details
```sql
SELECT e.*, c.code, c.name FROM api_enrollment e
JOIN api_course c ON e.course_id = c.id
WHERE e.student_id = <student_id>;
```

### Find pending payments
```sql
SELECT * FROM frontend_payment WHERE status = 'initiated' ORDER BY created_at DESC;
```

### Get payments by user
```sql
SELECT * FROM frontend_payment WHERE user_id = <user_id> ORDER BY created_at DESC;
```

---

## Database Statistics (Demo Data)

Based on the seeded data:
- **Teachers**: 4
- **Courses**: 5 (distributed among teachers)
- **Students**: 6
- **Enrollments**: 12 (some students in multiple courses)
- **Payments**: (dynamic; grows with user activity)

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Jan 30, 2026 | Initial ERD created; all 5 core entities documented |

