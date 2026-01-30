from django import forms
from api.models import Teacher, Course, Student, Enrollment


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email', 'phone', 'subject', 'hire_date']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone'}),
            'subject': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Subject'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'name', 'description', 'credits', 'teacher', 'capacity']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Course Code'}),
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Course Name'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Description', 'rows': 4}),
            'credits': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Credits'}),
            'teacher': forms.Select(attrs={'class': 'form-input'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Capacity'}),
        }


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'phone', 'grade_level']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone'}),
            'grade_level': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Grade Level'}),
        }


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course', 'grade']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-input'}),
            'course': forms.Select(attrs={'class': 'form-input'}),
            'grade': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Grade (optional)'}),
        }
