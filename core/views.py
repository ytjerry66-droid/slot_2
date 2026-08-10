from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from django.contrib.auth.models import User

from .models import *
from .forms import *


# =========================================
# HOME PAGE
# =========================================

def home(request):
    return render(request,'home.html')


# =========================================
# REGISTER USER
# =========================================

from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .models import Student,Department,Course


def register(request):

    departments = Department.objects.all()
    courses = Course.objects.all()

    if request.method == "POST":

        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        department_id = request.POST.get("department")
        course_id = request.POST.get("course")

        phone = request.POST.get("phone")
        dob = request.POST.get("dob")

        # create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        department = Department.objects.get(id=department_id)
        course = Course.objects.get(id=course_id)

        # create student
        Student.objects.create(
            user=user,
            department=department,
            course=course,
            phone=phone,
            dob=dob
        )

        return redirect("login")


    return render(request,"register.html",{
        "departments":departments,
        "courses":courses
    })

# =========================================
# LOGIN
# =========================================
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def user_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            # check role
            role = user.profile.role

            if role == "ADMIN":
                return redirect("admin_dashboard")

            elif role == "STAFF":
                return redirect("staff_dashboard")

            elif role == "STUDENT":
                return redirect("student_dashboard")

        else:
            return render(request,"login.html",{"error":"Invalid credentials"})

    return render(request,"login.html")


# =========================================
# LOGOUT
# =========================================

def user_logout(request):

    logout(request)

    return redirect('login')


# =========================================
# DASHBOARD REDIRECT
# =========================================
@login_required
def dashboard(request):

    profile = Profile.objects.get(user=request.user)

    if profile.role == "ADMIN":
        return redirect('/panel/dashboard/')

    elif profile.role == "STAFF":
        return redirect('/staff/dashboard/')

    else:
        return redirect('/student/dashboard/')

# =========================================
# ADMIN DASHBOARD
# =========================================

@login_required
def admin_dashboard(request):

    students = Student.objects.count()
    staff = Staff.objects.count()
    courses = Course.objects.count()

    context = {
        'students':students,
        'staff':staff,
        'courses':courses
    }

    return render(request,'admin/dashboard.html',context)


# =========================================
# MANAGE COURSES
# =========================================
@login_required
def manage_courses(request):

    courses = Course.objects.all()

    form = CourseForm()

    if request.method == "POST":

        form = CourseForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("manage_courses")

    return render(request,"admin/courses.html",{
        "form":form,
        "courses":courses
    })


# =========================================
# MANAGE DEPARTMENTS
# =========================================

@login_required
def manage_departments(request):

    departments = Department.objects.all()

    form = DepartmentForm()

    if request.method == "POST":

        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('manage_departments')

    return render(request,'admin/departments.html',{
        'departments':departments,
        'form':form
    })


# =========================================
# VIEW STUDENTS (ADMIN)
# =========================================

@login_required
def manage_students(request):

    students = Student.objects.all()

    return render(request,'admin/students.html',{
        'students':students
    })


# =========================================
# VIEW STAFF (ADMIN)
# =========================================

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Staff, Department

def manage_staff(request):

    departments = Department.objects.all()

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")
        department_id = request.POST.get("department")
        designation = request.POST.get("designation")
        joined_date = request.POST.get("joined_date")

        # create user
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # set role STAFF
        profile = user.profile
        profile.role = "STAFF"
        profile.save()

        # get department
        department = Department.objects.get(id=department_id)

        # create staff record
        Staff.objects.create(
            user=user,
            department=department,
            designation=designation,
            joined_date=joined_date
        )

        return redirect("manage_staff")

    staff = Staff.objects.select_related("user").all()

    return render(request,"admin/staff.html",{
        "staff": staff,
        "departments": departments
    })
# =========================================
# STAFF DASHBOARD
# =========================================

def staff_dashboard(request):

    assignments = Assignment.objects.all()

    return render(request, "staff/dashboard.html", {
        "assignments": assignments
    })
# =========================================
# CREATE ASSIGNMENT
# =========================================
from django.shortcuts import render, redirect
from .forms import AssignmentForm
from .models import Assignment


def create_assignment(request):

    if request.method == "POST":

        form = AssignmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("create_assignment")

    else:
        form = AssignmentForm()

    assignments = Assignment.objects.all()

    return render(request, "staff/create_assignment.html", {
        "form": form,
        "assignments": assignments
    })


    
# =========================================
# MARK ATTENDANCE
# =========================================

@login_required
def mark_attendance(request):

    students = Student.objects.all()

    if request.method == "POST":

        date = request.POST.get("date")

        for student in students:

            status = request.POST.get(str(student.id))

            Attendance.objects.create(
                student=student,
                course=student.course,
                date=date,
                status=status
            )

        return redirect('staff_dashboard')

    return render(request,'staff/attendance.html',{
        'students':students
    })


# =========================================
# STUDENT DASHBOARD
# =========================================

@login_required
def student_dashboard(request):

    student = Student.objects.get(user=request.user)

    assignments = Assignment.objects.filter(course=student.course)

    attendance = Attendance.objects.filter(student=student)

    return render(request,'student/dashboard.html',{
        'assignments':assignments,
        'attendance':attendance
    })


# =========================================
# VIEW ASSIGNMENTS
# =========================================

@login_required
def view_assignments(request):

    student = Student.objects.get(user=request.user)

    assignments = Assignment.objects.filter(course=student.course)

    return render(request,'student/assignments.html',{
        'assignments':assignments
    })


# =========================================
# SUBMIT ASSIGNMENT
# =========================================

@login_required
def submit_assignment(request):

    form = SubmissionForm()

    if request.method == "POST":

        form = SubmissionForm(request.POST,request.FILES)

        if form.is_valid():

            submission = form.save(commit=False)

            submission.student = Student.objects.get(user=request.user)

            submission.save()

            return redirect('student_dashboard')

    return render(request,'student/submit_assignment.html',{
        'form':form
    })


# =========================================
# VIEW ATTENDANCE
# =========================================

@login_required
def view_attendance(request):

    student = Student.objects.get(user=request.user)

    attendance = Attendance.objects.filter(student=student)

    return render(request,'student/attendance.html',{
        'attendance':attendance
    })


# =========================================
# NOTIFICATIONS
# =========================================

@login_required
def notifications(request):

    notes = Notification.objects.all()

    return render(request,'notifications/list.html',{
        'notes':notes
    })


# =========================================
# SEND NOTIFICATION
# =========================================

@login_required
def send_notification(request):

    form = NotificationForm()

    if request.method == "POST":

        form = NotificationForm(request.POST)

        if form.is_valid():

            note = form.save(commit=False)

            note.created_by = request.user

            note.save()

            return redirect('notifications')

    return render(request,'notifications/send.html',{
        'form':form
    })


# =========================================
# AI CHATBOT
# =========================================
from django.shortcuts import render

def chatbot(request):

    response = ""

    faq = {

        "what courses are available": "Our college offers courses like Computer Science, Electronics, Mechanical, Civil and Business Administration.",

        "how can i see my assignments": "You can view assignments from the Student Dashboard → Assignments section.",

        "how do i submit assignment": "Open the Assignments page and click the Submit button for the specific assignment.",

        "how can i check my attendance": "Go to Student Dashboard → Attendance to view your attendance records.",

        "who can upload assignments": "Assignments are uploaded by the teaching staff.",

        "how can i contact staff": "You can contact staff through the college portal or department office.",

        "what is the college timing": "College timing is generally from 9:00 AM to 4:00 PM.",

        "where can i see course details": "Course details are available in the Courses section.",

        "what is edusmart": "EduSmart is an AI-powered college management system for students, staff, and administrators.",

        "how to login": "Use your registered username and password on the login page.",

        "how to register": "Students can register through the registration page using their course and department details.",

        "what is assignment due date": "The due date is set by the staff and displayed in the assignment section.",

        "can i submit assignment late": "Late submissions depend on staff permission.",

        "how do i see notifications": "Notifications appear in the Notifications section of your dashboard.",

        "how to ask chatbot": "Simply type your question in the chatbot box and click Ask.",

        "who manages students": "Student records are managed by the Admin.",

        "what is attendance percentage required": "Students usually need at least 75% attendance.",

        "where is the college located": "The college is located at the main campus in the city center.",

        "what departments are available": "Departments include Computer Science, Electronics, Mechanical, Civil and Management.",

        "who can mark attendance": "Attendance is marked by staff members.",

        "how to reset password": "Contact the admin to reset your password.",

        "what is course duration": "Course duration depends on the program, typically 3–4 years.",

        "can students upload assignments": "Yes, students upload their assignments through the assignment submission page.",

        "who developed edusmart": "EduSmart was developed as a college management system project.",

        "how do i logout": "Click the Logout button in the dashboard menu."
    }


    if request.method == "POST":

        question = request.POST.get("question").lower()

        response = faq.get(question, "Sorry, I don't understand that question. Please ask about courses, attendance, assignments or college information.")

    return render(request,"chatbot/chatbot.html",{
        "response":response
    })

# =========================================
# CHAT HISTORY
# =========================================
from .models import ChatMessage
from django.contrib.auth.models import User


def chat(request, user_id):

    receiver = User.objects.get(id=user_id)

    messages = ChatMessage.objects.filter(
        sender__in=[request.user,receiver],
        receiver__in=[request.user,receiver]
    ).order_by("timestamp")


    if request.method == "POST":

        msg = request.POST.get("message")

        ChatMessage.objects.create(
            sender=request.user,
            receiver=receiver,
            message=msg
        )

    return render(request,"chat/chat.html",{
        "messages":messages,
        "receiver":receiver
    })

@login_required
def chat_history(request):

    chats = ChatbotQuery.objects.filter(user=request.user)

    return render(request,'chatbot/history.html',{
        'chats':chats
    })
def manage_fees(request):

    courses = Course.objects.all()

    if request.method == "POST":

        course_id = request.POST.get("course")
        amount = request.POST.get("amount")
        description = request.POST.get("description")

        course = Course.objects.get(id=course_id)

        Fee.objects.create(
            course=course,
            amount=amount,
            description=description
        )

    fees = Fee.objects.all()

    return render(request,"staff/fees.html",{
        "fees":fees,
        "courses":courses
    })
def student_fees(request):

    student = Student.objects.get(user=request.user)

    fees = Fee.objects.filter(course=student.course)

    return render(request,"student/fees.html",{
        "fees":fees
    })
def staff_chat(request):

    students = Profile.objects.filter(role="STUDENT")

    return render(request,"staff/chat_list.html",{
        "students":students
    })
from .models import Staff

def student_chat(request):

    staff = Staff.objects.all()

    return render(request,"student/chat_list.html",{
        "staff":staff
    })