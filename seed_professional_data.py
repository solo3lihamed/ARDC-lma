import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edu_platform.settings')
django.setup()

from users.models import CustomUser
from courses.models import Course, Module, Lesson

def seed_professional_data():
    print("🌱 Seeding professional data...")
    
    # Create professional teachers
    teachers_data = [
        {"username": "dr_sarah_chen", "email": "sarah@edufunny.com", "first_name": "Sarah", "last_name": "Chen"},
        {"username": "prof_james_wilson", "email": "james@edufunny.com", "first_name": "James", "last_name": "Wilson"},
        {"username": "dr_maria_garcia", "email": "maria@edufunny.com", "first_name": "Maria", "last_name": "Garcia"},
        {"username": "prof_david_kim", "email": "david@edufunny.com", "first_name": "David", "last_name": "Kim"},
    ]
    
    teachers = {}
    for t_data in teachers_data:
        teacher, created = CustomUser.objects.get_or_create(
            username=t_data['username'],
            defaults={
                'email': t_data['email'],
                'first_name': t_data['first_name'],
                'last_name': t_data['last_name'],
                'is_teacher': True
            }
        )
        if created:
            teacher.set_password('teacher123')
            teacher.save()
            print(f"✅ Created teacher: {teacher.get_full_name()}")
        teachers[t_data['username']] = teacher
    
    # Professional courses data
    courses_data = [
        {
            "title": "Python Programming Fundamentals",
            "description": "Master Python from scratch! Learn variables, loops, functions, OOP, and build real-world projects. Perfect for absolute beginners who want to start their coding journey.",
            "teacher": teachers['dr_sarah_chen'],
            "cover": "media/course_covers/python_fundamentals.png",
            "modules": [
                {
                    "title": "Getting Started with Python",
                    "lessons": [
                        {"title": "Introduction to Python & Setup", "duration": "12:30"},
                        {"title": "Your First Python Program", "duration": "08:45"},
                        {"title": "Understanding Variables & Data Types", "duration": "15:20"},
                    ]
                },
                {
                    "title": "Control Flow & Logic",
                    "lessons": [
                        {"title": "If Statements & Conditionals", "duration": "14:10"},
                        {"title": "Loops: For & While", "duration": "18:25"},
                        {"title": "Break, Continue & Pass", "duration": "10:15"},
                    ]
                },
                {
                    "title": "Functions & Modules",
                    "lessons": [
                        {"title": "Creating Your First Function", "duration": "13:40"},
                        {"title": "Parameters & Return Values", "duration": "16:55"},
                        {"title": "Lambda Functions & Map/Filter", "duration": "19:30"},
                        {"title": "Working with Modules & Packages", "duration": "14:20"},
                    ]
                },
                {
                    "title": "Object-Oriented Programming",
                    "lessons": [
                        {"title": "Classes & Objects Basics", "duration": "20:15"},
                        {"title": "Inheritance & Polymorphism", "duration": "22:40"},
                        {"title": "Encapsulation & Abstraction", "duration": "17:30"},
                    ]
                }
            ]
        },
        {
            "title": "Full Stack Web Development Bootcamp",
            "description": "Become a full-stack developer! Learn HTML, CSS, JavaScript, React, Node.js, Express, MongoDB, and deploy production-ready web applications.",
            "teacher": teachers['prof_james_wilson'],
            "cover": "media/course_covers/web_development.png",
            "modules": [
                {
                    "title": "Frontend Foundations",
                    "lessons": [
                        {"title": "HTML5 Semantic Elements", "duration": "16:20"},
                        {"title": "CSS Grid & Flexbox Mastery", "duration": "24:35"},
                        {"title": "Responsive Design Principles", "duration": "19:45"},
                        {"title": "CSS Animations & Transitions", "duration": "21:10"},
                    ]
                },
                {
                    "title": "JavaScript Deep Dive",
                    "lessons": [
                        {"title": "ES6+ Features & Syntax", "duration": "25:30"},
                        {"title": "Async/Await & Promises", "duration": "22:15"},
                        {"title": "DOM Manipulation Techniques", "duration": "18:50"},
                        {"title": "Fetch API & AJAX", "duration": "20:40"},
                    ]
                },
                {
                    "title": "React Framework",
                    "lessons": [
                        {"title": "React Components & Props", "duration": "23:25"},
                        {"title": "State Management with Hooks", "duration": "26:10"},
                        {"title": "React Router & Navigation", "duration": "19:35"},
                        {"title": "Context API & Redux Basics", "duration": "28:45"},
                    ]
                },
                {
                    "title": "Backend with Node.js",
                    "lessons": [
                        {"title": "Node.js & Express Setup", "duration": "17:20"},
                        {"title": "RESTful API Design", "duration": "24:50"},
                        {"title": "MongoDB & Mongoose ODM", "duration": "26:30"},
                        {"title": "Authentication & JWT", "duration": "29:15"},
                    ]
                },
                {
                    "title": "Deployment & DevOps",
                    "lessons": [
                        {"title": "Git & GitHub Workflow", "duration": "15:40"},
                        {"title": "Deploying to Heroku & Vercel", "duration": "21:25"},
                        {"title": "Docker Basics for Developers", "duration": "23:55"},
                    ]
                }
            ]
        },
        {
            "title": "Data Science & Machine Learning",
            "description": "Dive into data science! Learn Python libraries (NumPy, Pandas, Matplotlib), statistics, machine learning algorithms, and build predictive models.",
            "teacher": teachers['dr_maria_garcia'],
            "cover": "media/course_covers/data_science.png",
            "modules": [
                {
                    "title": "Python for Data Science",
                    "lessons": [
                        {"title": "NumPy Arrays & Operations", "duration": "20:30"},
                        {"title": "Pandas DataFrames Mastery", "duration": "25:45"},
                        {"title": "Data Cleaning & Preprocessing", "duration": "22:15"},
                    ]
                },
                {
                    "title": "Data Visualization",
                    "lessons": [
                        {"title": "Matplotlib Fundamentals", "duration": "18:40"},
                        {"title": "Seaborn for Statistical Plots", "duration": "21:20"},
                        {"title": "Interactive Dashboards with Plotly", "duration": "24:55"},
                    ]
                },
                {
                    "title": "Statistics & Probability",
                    "lessons": [
                        {"title": "Descriptive Statistics", "duration": "19:25"},
                        {"title": "Probability Distributions", "duration": "23:10"},
                        {"title": "Hypothesis Testing", "duration": "26:35"},
                        {"title": "Correlation & Regression", "duration": "24:20"},
                    ]
                },
                {
                    "title": "Machine Learning Algorithms",
                    "lessons": [
                        {"title": "Linear & Logistic Regression", "duration": "27:40"},
                        {"title": "Decision Trees & Random Forests", "duration": "25:15"},
                        {"title": "K-Means Clustering", "duration": "22:50"},
                        {"title": "Neural Networks Basics", "duration": "29:30"},
                    ]
                },
                {
                    "title": "Real-World Projects",
                    "lessons": [
                        {"title": "Customer Churn Prediction", "duration": "32:15"},
                        {"title": "Stock Price Forecasting", "duration": "28:45"},
                        {"title": "Image Classification with CNN", "duration": "35:20"},
                    ]
                }
            ]
        },
        {
            "title": "Mobile App Development with React Native",
            "description": "Build cross-platform mobile apps! Learn React Native, navigation, state management, API integration, and publish apps to iOS & Android stores.",
            "teacher": teachers['prof_david_kim'],
            "cover": "media/course_covers/mobile_development.png",
            "modules": [
                {
                    "title": "React Native Basics",
                    "lessons": [
                        {"title": "Setting Up Development Environment", "duration": "14:30"},
                        {"title": "Core Components & Styling", "duration": "19:45"},
                        {"title": "Flexbox Layout in React Native", "duration": "17:20"},
                    ]
                },
                {
                    "title": "Navigation & Routing",
                    "lessons": [
                        {"title": "Stack Navigator", "duration": "20:15"},
                        {"title": "Tab & Drawer Navigation", "duration": "22:40"},
                        {"title": "Passing Data Between Screens", "duration": "18:55"},
                    ]
                },
                {
                    "title": "State Management",
                    "lessons": [
                        {"title": "useState & useEffect Hooks", "duration": "21:30"},
                        {"title": "Context API for Global State", "duration": "24:10"},
                        {"title": "Redux Toolkit Integration", "duration": "26:45"},
                    ]
                },
                {
                    "title": "Working with APIs",
                    "lessons": [
                        {"title": "Fetch & Axios for API Calls", "duration": "19:25"},
                        {"title": "Handling Loading & Errors", "duration": "17:50"},
                        {"title": "Authentication Flow", "duration": "25:35"},
                    ]
                },
                {
                    "title": "Native Features",
                    "lessons": [
                        {"title": "Camera & Image Picker", "duration": "22:15"},
                        {"title": "Geolocation & Maps", "duration": "24:40"},
                        {"title": "Push Notifications", "duration": "20:55"},
                    ]
                },
                {
                    "title": "Publishing Your App",
                    "lessons": [
                        {"title": "Building for iOS", "duration": "18:30"},
                        {"title": "Building for Android", "duration": "19:45"},
                        {"title": "App Store Submission Guide", "duration": "23:20"},
                    ]
                }
            ]
        }
    ]
    
    dummy_video_path = 'media/lesson_videos/dummy_lesson.mp4'
    
    for c_data in courses_data:
        course, created = Course.objects.get_or_create(
            title=c_data['title'],
            defaults={
                'description': c_data['description'],
                'teacher': c_data['teacher']
            }
        )
        
        if created:
            # Attach cover image
            if os.path.exists(c_data['cover']):
                with open(c_data['cover'], 'rb') as f:
                    course.cover_image.save(os.path.basename(c_data['cover']), File(f), save=True)
            
            print(f"📚 Created course: {course.title}")
            
            for i, m_data in enumerate(c_data['modules']):
                module, _ = Module.objects.get_or_create(
                    course=course,
                    title=m_data['title'],
                    order=i
                )
                
                for j, l_data in enumerate(m_data['lessons']):
                    lesson = Lesson(
                        module=module,
                        title=l_data['title'],
                        order=j
                    )
                    
                    # Attach video
                    if os.path.exists(dummy_video_path):
                        with open(dummy_video_path, 'rb') as f:
                            lesson.video_file.save(
                                f'lesson_{course.id}_{i}_{j}.mp4',
                                File(f),
                                save=True
                            )
                    
                    print(f"   ✓ {l_data['title']} ({l_data.get('duration', 'N/A')})")
    
    # Create sample students
    students_data = [
        {"username": "alex_student", "email": "alex@student.com", "first_name": "Alex", "last_name": "Johnson"},
        {"username": "emma_learner", "email": "emma@student.com", "first_name": "Emma", "last_name": "Davis"},
    ]
    
    for s_data in students_data:
        student, created = CustomUser.objects.get_or_create(
            username=s_data['username'],
            defaults={
                'email': s_data['email'],
                'first_name': s_data['first_name'],
                'last_name': s_data['last_name'],
                'is_student': True
            }
        )
        if created:
            student.set_password('student123')
            student.save()
            print(f"👤 Created student: {student.get_full_name()}")
    
    print("\n✨ Professional seed data complete!")
    print("\n📋 Login Credentials:")
    print("   Teachers: dr_sarah_chen / teacher123")
    print("   Students: alex_student / student123")
    print("   Admin: Create with 'python manage.py createsuperuser'")

if __name__ == "__main__":
    seed_professional_data()
