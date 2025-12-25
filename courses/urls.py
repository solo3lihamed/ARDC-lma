from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<int:course_id>/', views.course_detail, name='course_detail'),
    path('<int:course_id>/enroll/', views.enroll_course, name='enroll_course'),
    path('lesson/<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
    
    # Course CRUD
    path('create/', views.create_course, name='create_course'),
    path('<int:course_id>/edit/', views.edit_course, name='edit_course'),
    path('<int:course_id>/delete/', views.delete_course, name='delete_course'),
    path('<int:course_id>/manage/', views.manage_course, name='manage_course'),
    
    # Module CRUD
    path('<int:course_id>/module/create/', views.create_module, name='create_module'),
    path('module/<int:module_id>/edit/', views.edit_module, name='edit_module'),
    path('module/<int:module_id>/delete/', views.delete_module, name='delete_module'),
    
    # Lesson CRUD
    path('module/<int:module_id>/lesson/create/', views.create_lesson, name='create_lesson'),
    path('lesson/<int:lesson_id>/edit/', views.edit_lesson, name='edit_lesson'),
    path('lesson/<int:lesson_id>/delete/', views.delete_lesson, name='delete_lesson'),
]
