from django.urls import path
from . import views


urlpatterns = [

    # =====================================
    # HOME
    # =====================================
    path('', views.home, name='home'),


    # =====================================
    # AUTHENTICATION
    # =====================================
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),


    # =====================================
    # ADMIN PANEL (RENAMED)
    # =====================================
    path('panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('panel/courses/', views.manage_courses, name='manage_courses'),

    path('panel/departments/', views.manage_departments, name='manage_departments'),

    path('panel/students/', views.manage_students, name='manage_students'),

    path('panel/staff/', views.manage_staff, name='manage_staff'),


    # =====================================
    # STAFF MODULE
    # =====================================
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),

    path('staff/create-assignment/', views.create_assignment, name='create_assignment'),

    path('staff/mark-attendance/', views.mark_attendance, name='mark_attendance'),


    # =====================================
    # STUDENT MODULE
    # =====================================
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),

    path('student/assignments/', views.view_assignments, name='view_assignments'),

    path('student/submit-assignment/', views.submit_assignment, name='submit_assignment'),

    path('student/attendance/', views.view_attendance, name='view_attendance'),


    # =====================================
    # NOTIFICATIONS
    # =====================================
    path('notifications/', views.notifications, name='notifications'),

    path('notifications/send/', views.send_notification, name='send_notification'),


    # =====================================
    # AI CHATBOT
    # =====================================
    path('chatbot/', views.chatbot, name='chatbot'),

    path('chatbot/history/', views.chat_history, name='chat_history'),
   path('staff/chat/', views.staff_chat, name='staff_chat'),
path('staff/fees/',views.manage_fees,name="manage_fees"),
path('chat/<int:user_id>/', views.chat, name="chat"),
path('student/fees/',views.student_fees,name="student_fees"),
path('student/chat/', views.student_chat, name='student_chat'),

]