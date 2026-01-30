from django.contrib import admin
from .models import Teacher, Course, Student, Enrollment


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'subject')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('subject', 'hire_date')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'teacher', 'credits', 'capacity')
    search_fields = ('code', 'name')
    list_filter = ('credits', 'teacher')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'grade_level', 'enrollment_date')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('grade_level', 'enrollment_date')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'grade', 'enrollment_date')
    search_fields = ('student__first_name', 'student__last_name', 'course__code')
    list_filter = ('course', 'enrollment_date')
