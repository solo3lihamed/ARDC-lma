from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
from courses.models import EnrollmentRequest

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    # Check if user is teacher, redirect to teacher dashboard
    if request.user.is_teacher:
        return redirect('teacher_dashboard')
    
    # Get enrolled courses (approved requests)
    enrolled_courses = []
    approved_requests = EnrollmentRequest.objects.filter(student=request.user, status='approved')
    for req in approved_requests:
        enrolled_courses.append(req.course)
    
    # Get all requests
    my_requests = EnrollmentRequest.objects.filter(student=request.user).order_by('-created_at')
    
    return render(request, 'users/dashboard.html', {
        'enrolled_courses': enrolled_courses,
        'my_requests': my_requests
    })

@login_required
def teacher_dashboard(request):
    # Only allow teachers
    if not request.user.is_teacher:
        messages.error(request, "You don't have permission to access teacher dashboard.")
        return redirect('dashboard')
    
    # Get teacher's courses
    from courses.models import Course
    my_courses = Course.objects.filter(teacher=request.user)
    
    # Calculate stats
    total_students = 0
    total_modules = 0
    total_lessons = 0
    
    for course in my_courses:
        total_students += EnrollmentRequest.objects.filter(course=course, status='approved').count()
        total_modules += course.modules.count()
        for module in course.modules.all():
            total_lessons += module.lessons.count()
    
    return render(request, 'users/teacher_dashboard.html', {
        'my_courses': my_courses,
        'total_courses': my_courses.count(),
        'total_students': total_students,
        'total_modules': total_modules,
        'total_lessons': total_lessons,
    })

@login_required
def profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.email = request.POST.get('email', '')
        user.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('profile')
    
    # Get user stats
    enrolled_count = EnrollmentRequest.objects.filter(student=request.user, status='approved').count()
    pending_count = EnrollmentRequest.objects.filter(student=request.user, status='pending').count()
    
    return render(request, 'users/profile.html', {
        'enrolled_count': enrolled_count,
        'pending_count': pending_count,
    })
