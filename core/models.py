from django.db import models
from django.contrib.auth.models import User


# =====================================
# USER PROFILE (ROLE MANAGEMENT)
# =====================================

class Profile(models.Model):

    ROLE_CHOICES = (
        ('ADMIN','Admin'),
        ('STAFF','Staff'),
        ('STUDENT','Student')
    )

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    role = models.CharField(max_length=10,choices=ROLE_CHOICES,default='STUDENT')

    phone = models.CharField(max_length=15,blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


# =====================================
# DEPARTMENT
# =====================================

class Department(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# =====================================
# COURSE
# =====================================

class Course(models.Model):

    course_name = models.CharField(max_length=200)
    course_code = models.CharField(max_length=50)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    duration = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_name


# =====================================
# STAFF
# =====================================

class Staff(models.Model):

    user = models.OneToOneField(User,on_delete=models.CASCADE)

    department = models.CharField(max_length=100)

    designation = models.CharField(max_length=100)

    joined_date = models.DateField()

    def __str__(self):
        return self.user.username
# =====================================
# STUDENT
# =====================================
class Student(models.Model):

    user = models.OneToOneField(User,on_delete=models.CASCADE)

    department = models.ForeignKey(Department,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    phone = models.CharField(max_length=15)

    dob = models.DateField()

    admission_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username
class ChatMessage(models.Model):

    sender = models.ForeignKey(User,on_delete=models.CASCADE,related_name="sender")

    receiver = models.ForeignKey(User,on_delete=models.CASCADE,related_name="receiver")

    message = models.TextField()

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message
class Fee(models.Model):

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    amount = models.IntegerField()

    description = models.CharField(max_length=200)

    def __str__(self):
        return self.course.course_name


class FeePayment(models.Model):

    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    fee = models.ForeignKey(Fee,on_delete=models.CASCADE)

    paid = models.BooleanField(default=False)

    payment_date = models.DateField(null=True,blank=True)
# =====================================
# ATTENDANCE
# =====================================

class Attendance(models.Model):

    STATUS = (
        ('Present','Present'),
        ('Absent','Absent')
    )

    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    date = models.DateField()

    status = models.CharField(max_length=10,choices=STATUS)

    def __str__(self):
        return f"{self.student} - {self.date}"


# =====================================
# STUDY MATERIAL
# =====================================

class StudyMaterial(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    uploaded_by = models.ForeignKey(
        Staff,
        on_delete=models.CASCADE
    )

    file = models.FileField(upload_to='materials/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# =====================================
# ASSIGNMENT
# =====================================
class Assignment(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    due_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
# =====================================
# ASSIGNMENT SUBMISSION
# =====================================

class Submission(models.Model):

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    file = models.FileField(upload_to='assignments/')

    submitted_at = models.DateTimeField(auto_now_add=True)

    grade = models.CharField(max_length=10,blank=True)

    feedback = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student} - {self.assignment}"


# =====================================
# NOTIFICATIONS
# =====================================

class Notification(models.Model):

    title = models.CharField(max_length=200)

    message = models.TextField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# =====================================
# AI CHATBOT QUERY
# =====================================

class ChatbotQuery(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question