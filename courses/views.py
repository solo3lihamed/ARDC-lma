from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, EnrollmentRequest

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    is_enrolled = False
    enrollment_status = None

    if request.user.is_authenticated:
        # Check if user has an approved request
        enrollment = EnrollmentRequest.objects.filter(student=request.user, course=course).first()
        if enrollment:
            enrollment_status = enrollment.status
            if enrollment.status == 'approved':
                is_enrolled = True
    
    context = {
        'course': course,
        'is_enrolled': is_enrolled,
        'enrollment_status': enrollment_status
    }
    return render(request, 'courses/course_detail.html', context)

@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        whatsapp = request.POST.get('whatsapp')
        email = request.POST.get('email')
        
        # Check if request already exists
        existing_request = EnrollmentRequest.objects.filter(student=request.user, course=course).exists()
        if existing_request:
            messages.warning(request, "You have already requested to join this course.")
            return redirect('course_detail', course_id=course.id)

        EnrollmentRequest.objects.create(
            student=request.user,
            course=course,
            full_name=full_name,
            whatsapp=whatsapp,
            email=email
        )
        messages.success(request, "Enrollment request sent! Please wait for admin approval.")
        return redirect('course_detail', course_id=course.id)
    
    return redirect('course_detail', course_id=course.id)
