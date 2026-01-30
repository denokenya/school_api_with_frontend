import io
import base64
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
from django.db.models import Count, Q
from api.models import Teacher, Course, Student, Enrollment


def generate_enrollment_chart():
    """Generate a pie chart of enrollments per course."""
    enrollments = Enrollment.objects.values('course__name').annotate(count=Count('id'))
    
    courses = [e['course__name'] for e in enrollments]
    counts = [e['count'] for e in enrollments]
    
    if not courses:
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.text(0.5, 0.5, 'No enrollment data available', ha='center', va='center', transform=ax.transAxes)
        ax.set_title('Enrollments by Course')
        return fig
    
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(counts, labels=courses, autopct='%1.1f%%', startangle=140)
    ax.set_title('Enrollments by Course', fontsize=14, fontweight='bold')
    
    return fig


def generate_students_per_course_chart():
    """Generate a bar chart showing students per course."""
    courses = Course.objects.annotate(student_count=Count('enrollments__student', distinct=True)).order_by('-student_count')[:10]
    
    course_names = [c.name for c in courses]
    student_counts = [c.student_count for c in courses]
    
    if not course_names:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, 'No course data available', ha='center', va='center', transform=ax.transAxes)
        ax.set_title('Students Per Course')
        return fig
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(course_names, student_counts, color='steelblue')
    ax.set_xlabel('Course')
    ax.set_ylabel('Number of Students')
    ax.set_title('Students Per Course (Top 10)', fontsize=14, fontweight='bold')
    ax.tick_params(axis='x', rotation=45)
    fig.tight_layout()
    
    return fig


def generate_teacher_courses_chart():
    """Generate a bar chart showing courses per teacher."""
    teachers = Teacher.objects.annotate(course_count=Count('courses')).order_by('-course_count')[:10]
    
    teacher_names = [f"{t.first_name} {t.last_name}" for t in teachers]
    course_counts = [t.course_count for t in teachers]
    
    if not teacher_names:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, 'No teacher data available', ha='center', va='center', transform=ax.transAxes)
        ax.set_title('Courses Per Teacher')
        return fig
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(teacher_names, course_counts, color='seagreen')
    ax.set_xlabel('Teacher')
    ax.set_ylabel('Number of Courses')
    ax.set_title('Courses Per Teacher (Top 10)', fontsize=14, fontweight='bold')
    ax.tick_params(axis='x', rotation=45)
    fig.tight_layout()
    
    return fig


def generate_grade_distribution_chart():
    """Generate a bar chart of grade distribution (letter grades)."""
    enrollments = Enrollment.objects.values_list('grade', flat=True).filter(grade__isnull=False)
    grades = list(enrollments)
    
    if not grades:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, 'No grade data available', ha='center', va='center', transform=ax.transAxes)
        ax.set_title('Grade Distribution')
        return fig
    
    # Count occurrences of each grade
    from collections import Counter
    grade_counts = Counter(grades)
    sorted_grades = sorted(grade_counts.keys())
    counts = [grade_counts[g] for g in sorted_grades]
    
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(sorted_grades, counts, color='coral', edgecolor='black')
    ax.set_xlabel('Grade')
    ax.set_ylabel('Frequency')
    ax.set_title('Grade Distribution', fontsize=14, fontweight='bold')
    fig.tight_layout()
    
    return fig


def fig_to_base64(fig):
    """Convert matplotlib figure to base64 string for embedding in HTML."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close(fig)
    return image_base64


def get_school_statistics():
    """Get overall school statistics."""
    return {
        'total_teachers': Teacher.objects.count(),
        'total_courses': Course.objects.count(),
        'total_students': Student.objects.count(),
        'total_enrollments': Enrollment.objects.count(),
    }
