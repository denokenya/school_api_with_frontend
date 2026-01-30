from django.core.management.base import BaseCommand
from datetime import date
from api.models import Teacher, Course, Student, Enrollment


class Command(BaseCommand):
    help = 'Populate the database with sample school data'

    def handle(self, *args, **options):
        # Clear existing data
        Teacher.objects.all().delete()
        Course.objects.all().delete()
        Student.objects.all().delete()
        Enrollment.objects.all().delete()

        # Create Teachers
        teachers = [
            Teacher.objects.create(
                first_name='John',
                last_name='Smith',
                email='john.smith@school.edu',
                phone='555-0101',
                subject='Mathematics',
                hire_date=date(2020, 8, 15)
            ),
            Teacher.objects.create(
                first_name='Sarah',
                last_name='Johnson',
                email='sarah.johnson@school.edu',
                phone='555-0102',
                subject='Physics',
                hire_date=date(2021, 9, 1)
            ),
            Teacher.objects.create(
                first_name='Michael',
                last_name='Brown',
                email='michael.brown@school.edu',
                phone='555-0103',
                subject='English',
                hire_date=date(2019, 8, 20)
            ),
            Teacher.objects.create(
                first_name='Emily',
                last_name='Davis',
                email='emily.davis@school.edu',
                phone='555-0104',
                subject='Chemistry',
                hire_date=date(2022, 1, 10)
            ),
        ]

        # Create Courses
        courses = [
            Course.objects.create(
                code='MATH101',
                name='Calculus I',
                description='Introduction to differential calculus',
                credits=4,
                teacher=teachers[0],
                capacity=30
            ),
            Course.objects.create(
                code='MATH102',
                name='Algebra II',
                description='Advanced algebraic concepts',
                credits=3,
                teacher=teachers[0],
                capacity=25
            ),
            Course.objects.create(
                code='PHY101',
                name='Physics I',
                description='Classical mechanics and thermodynamics',
                credits=4,
                teacher=teachers[1],
                capacity=28
            ),
            Course.objects.create(
                code='ENG101',
                name='English Literature',
                description='Analysis of classic literature',
                credits=3,
                teacher=teachers[2],
                capacity=20
            ),
            Course.objects.create(
                code='CHEM101',
                name='General Chemistry',
                description='Fundamentals of chemistry',
                credits=4,
                teacher=teachers[3],
                capacity=25
            ),
        ]

        # Create Students
        students = [
            Student.objects.create(
                first_name='Alice',
                last_name='Anderson',
                email='alice.anderson@student.edu',
                phone='555-1001',
                grade_level='Junior'
            ),
            Student.objects.create(
                first_name='Bob',
                last_name='Baker',
                email='bob.baker@student.edu',
                phone='555-1002',
                grade_level='Senior'
            ),
            Student.objects.create(
                first_name='Charlie',
                last_name='Chen',
                email='charlie.chen@student.edu',
                phone='555-1003',
                grade_level='Junior'
            ),
            Student.objects.create(
                first_name='Diana',
                last_name='Daniels',
                email='diana.daniels@student.edu',
                phone='555-1004',
                grade_level='Sophomore'
            ),
            Student.objects.create(
                first_name='Edward',
                last_name='Evans',
                email='edward.evans@student.edu',
                phone='555-1005',
                grade_level='Senior'
            ),
            Student.objects.create(
                first_name='Fiona',
                last_name='Foster',
                email='fiona.foster@student.edu',
                phone='555-1006',
                grade_level='Junior'
            ),
        ]

        # Create Enrollments
        enrollments_data = [
            (students[0], courses[0], 'A'),
            (students[0], courses[2], 'B'),
            (students[1], courses[0], 'B'),
            (students[1], courses[1], 'A'),
            (students[2], courses[1], 'A'),
            (students[2], courses[4], 'B'),
            (students[3], courses[2], 'A'),
            (students[3], courses[3], 'A'),
            (students[4], courses[0], 'C'),
            (students[4], courses[3], 'B'),
            (students[5], courses[1], 'A'),
            (students[5], courses[4], 'A'),
        ]

        for student, course, grade in enrollments_data:
            Enrollment.objects.create(
                student=student,
                course=course,
                grade=grade
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created:\n'
                f'  - {len(teachers)} teachers\n'
                f'  - {len(courses)} courses\n'
                f'  - {len(students)} students\n'
                f'  - {len(enrollments_data)} enrollments'
            )
        )
