from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, EnrollmentRequest, Lesson, Module
from .forms import CourseForm, ModuleForm, LessonForm

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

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

def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    course = lesson.module.course
    is_enrolled = False
    
    if request.user.is_authenticated:
        enrollment = EnrollmentRequest.objects.filter(
            student=request.user, 
            course=course, 
            status='approved'
        ).first()
        if enrollment or request.user == course.teacher or request.user.is_staff:
            is_enrolled = True
    
    # Get all lessons in the module for navigation
    module_lessons = lesson.module.lessons.all()
    
    # Find previous and next lessons
    lesson_list = list(module_lessons)
    current_index = lesson_list.index(lesson)
    previous_lesson = lesson_list[current_index - 1] if current_index > 0 else None
    next_lesson = lesson_list[current_index + 1] if current_index < len(lesson_list) - 1 else None
    
    context = {
        'lesson': lesson,
        'course': course,
        'module': lesson.module,
        'is_enrolled': is_enrolled,
        'previous_lesson': previous_lesson,
        'next_lesson': next_lesson,
        'module_lessons': module_lessons,
    }
    return render(request, 'courses/lesson_detail.html', context)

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

# Teacher CRUD Operations
@login_required
def create_course(request):
    if not request.user.is_teacher:
        messages.error(request, "Only teachers can create courses.")
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.teacher = request.user
            course.save()
            messages.success(request, f"Course '{course.title}' created successfully!")
            return redirect('teacher_dashboard')
    else:
        form = CourseForm()
    
    return render(request, 'courses/course_form.html', {'form': form, 'action': 'Create'})

@login_required
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to edit this course.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, f"Course '{course.title}' updated successfully!")
            return redirect('teacher_dashboard')
    else:
        form = CourseForm(instance=course)
    
    return render(request, 'courses/course_form.html', {
        'form': form,
        'action': 'Edit',
        'course': course
    })

@login_required
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to delete this course.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        course_title = course.title
        course.delete()
        messages.success(request, f"Course '{course_title}' deleted successfully!")
        return redirect('teacher_dashboard')
    
    return render(request, 'courses/course_confirm_delete.html', {'course': course})

@login_required
def manage_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to manage this course.")
        return redirect('teacher_dashboard')
    
    modules = course.modules.all().order_by('order')
    
    return render(request, 'courses/manage_course.html', {
        'course': course,
        'modules': modules
    })

@login_required
def create_module(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to add modules to this course.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        form = ModuleForm(request.POST)
        if form.is_valid():
            module = form.save(commit=False)
            module.course = course
            module.save()
            messages.success(request, f"Module '{module.title}' created successfully!")
            return redirect('manage_course', course_id=course.id)
    else:
        form = ModuleForm()
    
    return render(request, 'courses/module_form.html', {
        'form': form,
        'action': 'Create',
        'course': course
    })

@login_required
def edit_module(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    course = module.course
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to edit this module.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        form = ModuleForm(request.POST, instance=module)
        if form.is_valid():
            form.save()
            messages.success(request, f"Module '{module.title}' updated successfully!")
            return redirect('manage_course', course_id=course.id)
    else:
        form = ModuleForm(instance=module)
    
    return render(request, 'courses/module_form.html', {
        'form': form,
        'action': 'Edit',
        'module': module,
        'course': course
    })

@login_required
def delete_module(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    course = module.course
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to delete this module.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        module_title = module.title
        module.delete()
        messages.success(request, f"Module '{module_title}' deleted successfully!")
        return redirect('manage_course', course_id=course.id)
    
    return render(request, 'courses/module_confirm_delete.html', {
        'module': module,
        'course': course
    })

@login_required
def create_lesson(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    course = module.course
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to add lessons to this module.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.module = module
            lesson.save()
            messages.success(request, f"Lesson '{lesson.title}' created successfully!")
            return redirect('manage_course', course_id=course.id)
    else:
        form = LessonForm()
    
    return render(request, 'courses/lesson_form.html', {
        'form': form,
        'action': 'Create',
        'module': module,
        'course': course
    })

@login_required
def edit_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    module = lesson.module
    course = module.course
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to edit this lesson.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES, instance=lesson)
        if form.is_valid():
            form.save()
            messages.success(request, f"Lesson '{lesson.title}' updated successfully!")
            return redirect('manage_course', course_id=course.id)
    else:
        form = LessonForm(instance=lesson)
    
    return render(request, 'courses/lesson_form.html', {
        'form': form,
        'action': 'Edit',
        'lesson': lesson,
        'module': module,
        'course': course
    })

@login_required
def delete_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    module = lesson.module
    course = module.course
    
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, "You don't have permission to delete this lesson.")
        return redirect('teacher_dashboard')
    
    if request.method == 'POST':
        lesson_title = lesson.title
        lesson.delete()
        messages.success(request, f"Lesson '{lesson_title}' deleted successfully!")
        return redirect('manage_course', course_id=course.id)
    
    return render(request, 'courses/lesson_confirm_delete.html', {
        'lesson': lesson,
        'module': module,
        'course': course
    })
