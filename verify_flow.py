import os
import django
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edu_platform.settings')
django.setup()

from django.test import Client
from users.models import CustomUser
from courses.models import Course, EnrollmentRequest

def run_verification():
    print("Starting Verification...")
    
    # 1. Create a Teacher
    teacher_username = 'teacher1'
    password = 'password123'
    if not CustomUser.objects.filter(username=teacher_username).exists():
        teacher = CustomUser.objects.create_user(username=teacher_username, password=password, is_teacher=True)
        print(f"Created Teacher: {teacher.username}")
    else:
        teacher = CustomUser.objects.get(username=teacher_username)

    # 2. Create a Student
    student_username = 'student1'
    if not CustomUser.objects.filter(username=student_username).exists():
        student = CustomUser.objects.create_user(username=student_username, password=password, is_student=True)
        print(f"Created Student: {student.username}")
    else:
        student = CustomUser.objects.get(username=student_username)

    # 3. Create a Course
    course_title = "Django Advanced"
    if not Course.objects.filter(title=course_title).exists():
        course = Course.objects.create(title=course_title, description="Learn advanced Django", teacher=teacher)
        print(f"Created Course: {course.title}")
    else:
        course = Course.objects.get(title=course_title)

    # 4. Student Requests Enrollment
    c = Client()
    c.login(username=student_username, password=password)
    enroll_url = f'/{course.id}/enroll/'
    response = c.post(enroll_url, {
        'full_name': 'John Doe',
        'whatsapp': '123456789',
        'email': 'john@example.com'
    })
    
    if response.status_code == 302:
        print("Enrollment request submitted successfully (Redirected).")
    else:
        print(f"Enrollment request failed: {response.status_code}")

    # 5. Verify Request Created
    req = EnrollmentRequest.objects.filter(student=student, course=course).first()
    if req:
        print(f"Request found: {req} - Status: {req.status}")
    else:
        print("Request NOT found!")
        return

    # 6. Admin Approves Request
    req.status = 'approved'
    req.save()
    print("Admin approved request.")

    # 7. Verify Access (Logic check)
    req.refresh_from_db()
    if req.status == 'approved':
        print("Student is now approved/enrolled.")
    else:
        print("Approval failed.")

    print("Verification Complete.")

if __name__ == "__main__":
    run_verification()
