from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from courses.models import EnrollmentRequest

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('course_list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    # Get user's enrollment requests
    my_requests = EnrollmentRequest.objects.filter(student=request.user)
    
    # Get enrolled courses (approved requests)
    enrolled_courses = [req.course for req in my_requests if req.status == 'approved']
    
    context = {
        'my_requests': my_requests,
        'enrolled_courses': enrolled_courses,
    }
    return render(request, 'users/dashboard.html', context)
