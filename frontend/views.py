from django.shortcuts import render, get_object_or_404, redirect
from api.models import Teacher, Course, Student, Enrollment
from django.contrib import messages
from .forms import TeacherForm, CourseForm, StudentForm, EnrollmentForm
from django.db import models
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
import re
import json
from .models import Payment
from . import tibco
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


def dashboard(request):
    """Display dashboard with statistics"""
    context = {
        'teachers_count': Teacher.objects.count(),
        'courses_count': Course.objects.count(),
        'students_count': Student.objects.count(),
        'enrollments_count': Enrollment.objects.count(),
    }
    return render(request, 'frontend/dashboard.html', context)


# ===== TEACHERS =====

def teachers_list(request):
    """Display list of all teachers"""
    q = request.GET.get('q', '').strip()
    teachers = Teacher.objects.all()
    if q:
        teachers = teachers.filter(
            models.Q(first_name__icontains=q) |
            models.Q(last_name__icontains=q) |
            models.Q(email__icontains=q) |
            models.Q(subject__icontains=q)
        )
    context = {'teachers': teachers, 'q': q}
    return render(request, 'frontend/teachers_list.html', context)


def teacher_detail(request, pk):
    """Display teacher detail and their courses"""
    teacher = get_object_or_404(Teacher, pk=pk)
    courses = teacher.courses.all()
    context = {'teacher': teacher, 'courses': courses}
    return render(request, 'frontend/teacher_detail.html', context)


def teacher_create(request):
    """Create a new teacher"""
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher created successfully!')
            return redirect('frontend:teachers_list')
    else:
        form = TeacherForm()
    context = {'form': form, 'title': 'Create Teacher'}
    return render(request, 'frontend/form.html', context)


def teacher_update(request, pk):
    """Update an existing teacher"""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher updated successfully!')
            return redirect('frontend:teacher_detail', pk=teacher.pk)
    else:
        form = TeacherForm(instance=teacher)
    context = {'form': form, 'title': f'Update {teacher.first_name} {teacher.last_name}', 'object': teacher}
    return render(request, 'frontend/form.html', context)


def teacher_delete(request, pk):
    """Delete a teacher"""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted successfully!')
        return redirect('frontend:teachers_list')
    context = {'object': teacher, 'object_type': 'Teacher'}
    return render(request, 'frontend/confirm_delete.html', context)


# ===== COURSES =====

def courses_list(request):
    """Display list of all courses"""
    q = request.GET.get('q', '').strip()
    courses = Course.objects.select_related('teacher').all()
    if q:
        courses = courses.filter(
            models.Q(code__icontains=q) |
            models.Q(name__icontains=q) |
            models.Q(description__icontains=q) |
            models.Q(teacher__first_name__icontains=q) |
            models.Q(teacher__last_name__icontains=q)
        )
    context = {'courses': courses, 'q': q}
    return render(request, 'frontend/courses_list.html', context)


def course_detail(request, pk):
    """Display course detail and enrolled students"""
    course = get_object_or_404(Course, pk=pk)
    enrollments = course.enrollments.all()
    available_seats = course.capacity - enrollments.count()
    context = {
        'course': course,
        'enrollments': enrollments,
        'available_seats': available_seats
    }
    return render(request, 'frontend/course_detail.html', context)


def course_create(request):
    """Create a new course"""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course created successfully!')
            return redirect('frontend:courses_list')
    else:
        form = CourseForm()
    context = {'form': form, 'title': 'Create Course'}
    return render(request, 'frontend/form.html', context)


def course_update(request, pk):
    """Update an existing course"""
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('frontend:course_detail', pk=course.pk)
    else:
        form = CourseForm(instance=course)
    context = {'form': form, 'title': f'Update {course.code}', 'object': course}
    return render(request, 'frontend/form.html', context)


def course_delete(request, pk):
    """Delete a course"""
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('frontend:courses_list')
    context = {'object': course, 'object_type': 'Course'}
    return render(request, 'frontend/confirm_delete.html', context)


# ===== STUDENTS =====

def students_list(request):
    """Display list of all students"""
    q = request.GET.get('q', '').strip()
    students = Student.objects.all()
    if q:
        students = students.filter(
            models.Q(first_name__icontains=q) |
            models.Q(last_name__icontains=q) |
            models.Q(email__icontains=q) |
            models.Q(grade_level__icontains=q)
        )
    context = {'students': students, 'q': q}
    return render(request, 'frontend/students_list.html', context)


def student_detail(request, pk):
    """Display student detail and their enrollments"""
    student = get_object_or_404(Student, pk=pk)
    enrollments = student.enrollments.all()
    context = {'student': student, 'enrollments': enrollments}
    return render(request, 'frontend/student_detail.html', context)


def student_create(request):
    """Create a new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student created successfully!')
            return redirect('frontend:students_list')
    else:
        form = StudentForm()
    context = {'form': form, 'title': 'Create Student'}
    return render(request, 'frontend/form.html', context)


def student_update(request, pk):
    """Update an existing student"""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('frontend:student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    context = {'form': form, 'title': f'Update {student.first_name} {student.last_name}', 'object': student}
    return render(request, 'frontend/form.html', context)


def student_delete(request, pk):
    """Delete a student"""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('frontend:students_list')
    context = {'object': student, 'object_type': 'Student'}
    return render(request, 'frontend/confirm_delete.html', context)


# ===== ENROLLMENTS =====

def enrollments_list(request):
    """Display list of all enrollments"""
    q = request.GET.get('q', '').strip()
    enrollments = Enrollment.objects.select_related('student', 'course').all()
    if q:
        enrollments = enrollments.filter(
            models.Q(student__first_name__icontains=q) |
            models.Q(student__last_name__icontains=q) |
            models.Q(course__code__icontains=q) |
            models.Q(course__name__icontains=q)
        )
    context = {'enrollments': enrollments, 'q': q}
    return render(request, 'frontend/enrollments_list.html', context)


def global_search(request):
    """Search across teachers, courses, students and enrollments"""
    q = request.GET.get('q', '').strip()
    teachers = courses = students = enrollments = []
    if q:
        teachers = list(Teacher.objects.filter(
            models.Q(first_name__icontains=q) |
            models.Q(last_name__icontains=q) |
            models.Q(email__icontains=q) |
            models.Q(subject__icontains=q)
        )[:50])

        courses = list(Course.objects.select_related('teacher').filter(
            models.Q(code__icontains=q) |
            models.Q(name__icontains=q) |
            models.Q(description__icontains=q) |
            models.Q(teacher__first_name__icontains=q) |
            models.Q(teacher__last_name__icontains=q)
        )[:50])

        students = list(Student.objects.filter(
            models.Q(first_name__icontains=q) |
            models.Q(last_name__icontains=q) |
            models.Q(email__icontains=q) |
            models.Q(grade_level__icontains=q)
        )[:50])

        enrollments = list(Enrollment.objects.select_related('student', 'course').filter(
            models.Q(student__first_name__icontains=q) |
            models.Q(student__last_name__icontains=q) |
            models.Q(course__code__icontains=q) |
            models.Q(course__name__icontains=q)
        )[:50])

    context = {
        'q': q,
        'teachers': teachers,
        'courses': courses,
        'students': students,
        'enrollments': enrollments,
    }
    return render(request, 'frontend/search_results.html', context)


def live_search(request):
    """Return JSON search results for live search as user types"""
    q = request.GET.get('q', '').strip()
    
    if not q or len(q) < 2:
        return JsonResponse({
            'teachers': [],
            'courses': [],
            'students': [],
            'enrollments': []
        })
    
    # Search across all models
    teachers = Teacher.objects.filter(
        models.Q(first_name__icontains=q) |
        models.Q(last_name__icontains=q) |
        models.Q(email__icontains=q) |
        models.Q(subject__icontains=q)
    )[:5]
    
    courses = Course.objects.filter(
        models.Q(code__icontains=q) |
        models.Q(name__icontains=q) |
        models.Q(description__icontains=q)
    )[:5]
    
    students = Student.objects.filter(
        models.Q(first_name__icontains=q) |
        models.Q(last_name__icontains=q) |
        models.Q(email__icontains=q) |
        models.Q(grade_level__icontains=q)
    )[:5]
    
    enrollments = Enrollment.objects.filter(
        models.Q(student__first_name__icontains=q) |
        models.Q(student__last_name__icontains=q) |
        models.Q(course__code__icontains=q) |
        models.Q(course__name__icontains=q)
    )[:5]
    
    # Format results as JSON
    return JsonResponse({
        'teachers': [{'id': t.id, 'name': f"{t.first_name} {t.last_name}", 'subject': t.subject} for t in teachers],
        'courses': [{'id': c.id, 'code': c.code, 'name': c.name} for c in courses],
        'students': [{'id': s.id, 'name': f"{s.first_name} {s.last_name}", 'grade': s.grade_level} for s in students],
        'enrollments': [{'id': e.id, 'student': f"{e.student.first_name} {e.student.last_name}", 'course': f"{e.course.code} - {e.course.name}"} for e in enrollments]
    })


def enrollment_create(request):
    """Create a new enrollment"""
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save(commit=False)
            # Check capacity
            if enrollment.course.enrollments.count() >= enrollment.course.capacity:
                messages.error(request, 'Course is at full capacity!')
            else:
                enrollment.save()
                messages.success(request, 'Enrollment created successfully!')
                return redirect('frontend:enrollments_list')
    else:
        form = EnrollmentForm()
    context = {'form': form, 'title': 'Create Enrollment'}
    return render(request, 'frontend/form.html', context)


def enrollment_delete(request, pk):
    """Delete an enrollment"""
    enrollment = get_object_or_404(Enrollment, pk=pk)
    if request.method == 'POST':
        enrollment.delete()
        messages.success(request, 'Enrollment deleted successfully!')
        return redirect('frontend:enrollments_list')
    context = {'object': enrollment, 'object_type': 'Enrollment'}
    return render(request, 'frontend/confirm_delete.html', context)


# ===== REPORTS =====

def reports_dashboard(request):
    """Display reports dashboard with all available diagrams"""
    from .reports import (
        generate_enrollment_chart, generate_students_per_course_chart,
        generate_teacher_courses_chart, generate_grade_distribution_chart,
        fig_to_base64, get_school_statistics
    )
    
    # Generate charts
    enrollment_chart = fig_to_base64(generate_enrollment_chart())
    students_chart = fig_to_base64(generate_students_per_course_chart())
    teachers_chart = fig_to_base64(generate_teacher_courses_chart())
    grades_chart = fig_to_base64(generate_grade_distribution_chart())
    
    context = {
        'enrollment_chart': enrollment_chart,
        'students_chart': students_chart,
        'teachers_chart': teachers_chart,
        'grades_chart': grades_chart,
        'stats': get_school_statistics(),
    }
    return render(request, 'frontend/reports_dashboard.html', context)


def login_view(request):
    """Custom login view (uses Django auth)"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully')
            return redirect('frontend:dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'frontend/login.html', {})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out')
    return redirect('frontend:dashboard')


@login_required
def mpesa_payment(request):
    """Render the M-Pesa payment page (requires login)"""
    return render(request, 'frontend/mpesa_payment.html', {})


def mpesa_submit(request):
    """Handle a simulated M-Pesa STK push request.

    This simulates calling M-Pesa API and returns JSON indicating success.
    Replace with real Safaricom API integration when ready.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    phone = request.POST.get('phone', '').strip()
    amount = request.POST.get('amount', '').strip()

    # basic validation
    if not re.match(r'^7[0-9]{8}$|^2547[0-9]{8}$', phone) and not re.match(r'^\+2547[0-9]{8}$', phone):
        return JsonResponse({'error': 'Invalid phone number format. Use 7XXXXXXXX or +2547XXXXXXXX.'}, status=400)
    try:
        amount_val = float(amount)
        if amount_val <= 0:
            raise ValueError()
    except Exception:
        return JsonResponse({'error': 'Invalid amount'}, status=400)

    # Simulate STK push: in real integration you'd call Safaricom API here.
    # For now we return a simulated transaction reference and instruct user to check phone.
    import uuid
    checkout_request_id = str(uuid.uuid4())

    # Persist simulated payment attempt
    payment = Payment.objects.create(
        user=request.user if request.user.is_authenticated else None,
        phone=phone,
        amount=amount_val,
        status='initiated',
        checkout_request_id=checkout_request_id
    )

    # Send to Tibco (non-blocking best-effort; we call synchronously here but errors won't break the flow)
    try:
        tibco_result = tibco.send_payment_to_tibco(payment)
        # Optionally, log tibco_result or update payment.status based on response
    except Exception:
        tibco_result = {'status': 'error', 'reason': 'exception'}

    # Broadcast payment created event to WebSocket clients
    try:
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)('payments', {
            'type': 'payment.created',
            'event': 'payment.created',
            'payment_id': payment.id,
            'phone': payment.phone,
            'amount': str(payment.amount),
            'status': payment.status,
        })
    except Exception:
        # ignore broadcasting errors in view
        pass

    return JsonResponse({'status': 'initiated', 'checkout_request_id': checkout_request_id, 'payment_id': payment.id, 'tibco': tibco_result, 'message': 'M-Pesa STK Push initiated. Check your phone.'})


@login_required
def payments_list(request):
    """Show payments for the logged in user; staff see all payments."""
    if request.user.is_staff:
        payments = Payment.objects.all()
    else:
        payments = Payment.objects.filter(user=request.user)
    context = {'payments': payments}
    return render(request, 'frontend/payments_list.html', context)


@login_required
def payment_detail(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    # authorize: non-staff users can only view their own payments
    if not request.user.is_staff and payment.user != request.user:
        messages.error(request, 'Not authorized to view this payment')
        return redirect('frontend:payments_list')
    context = {'payment': payment}
    return render(request, 'frontend/payment_detail.html', context)
