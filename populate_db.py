import os
import django
import shutil
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edu_platform.settings')
django.setup()

from users.models import CustomUser
from courses.models import Course, Module, Lesson

def populate():
    print("Populating data...")
    
    # Ensure Teacher
    teacher_name = 'SmartTeacher'
    if not CustomUser.objects.filter(username=teacher_name).exists():
        teacher = CustomUser.objects.create_user(username=teacher_name, password='password123', is_teacher=True)
        print(f"Created Teacher: {teacher_name}")
    else:
        teacher = CustomUser.objects.get(username=teacher_name)
    
    # Courses Data
    courses_data = [
        {
            "title": "Python for Absolute Beginners",
            "description": "Start your coding journey with Python. No prior experience needed!",
            "modules": [
                {"title": "Introduction", "lessons": ["What is Python?", "Installing Python"]},
                {"title": "Basics", "lessons": ["Variables", "Loops", "Functions"]}
            ]
        },
        {
            "title": "Advanced Django Masterclass",
            "description": "Deep dive into Django internals, ORM optimization, and security.",
            "modules": [
                {"title": "ORM Deep Dive", "lessons": ["Select Related vs Prefetch Related", "Aggregations"]},
                {"title": "Security", "lessons": ["CSRF & XSS", "Authentication Best Practices"]}
            ]
        },
        {
            "title": "Web Design with Neo-Brutalism",
            "description": "Learn to make ugly things look cool and validated.",
            "modules": [
                {"title": "Theory", "lessons": ["History of Brutalism", "Color Theory"]},
                {"title": "Practice", "lessons": ["CSS Grid", "Shadows & Borders"]}
            ]
        }
    ]

    dummy_video_path = 'media/lesson_videos/dummy_lesson.mp4'

    for c_data in courses_data:
        course, created = Course.objects.get_or_create(
            title=c_data['title'],
            defaults={'description': c_data['description'], 'teacher': teacher}
        )
        if created:
            print(f"Created Course: {course.title}")
        
        for i, m_data in enumerate(c_data['modules']):
            module, _ = Module.objects.get_or_create(course=course, title=m_data['title'], order=i)
            
            for j, l_title in enumerate(m_data['lessons']):
                if not Lesson.objects.filter(module=module, title=l_title).exists():
                    lesson = Lesson(module=module, title=l_title, order=j)
                    # Attach video
                    if os.path.exists(dummy_video_path):
                        with open(dummy_video_path, 'rb') as f:
                            lesson.video_file.save(f'lesson_{course.id}_{i}_{j}.mp4', File(f), save=True)
                    else:
                        print("Dummy video not found, skipping video attachment.")
                        lesson.save()
                    print(f"  Added Lesson: {l_title}")

    print("Population Complete!")

if __name__ == "__main__":
    populate()
