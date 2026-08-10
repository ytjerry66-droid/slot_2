from django import forms
from django.contrib.auth.models import User
from .models import *
from .models import Course
from .models import Staff
from .models import Assignment


class AssignmentForm(forms.ModelForm):

    class Meta:
        model = Assignment
        fields = ['title','description','course','due_date']

class StaffForm(forms.ModelForm):

    class Meta:
        model = Staff
        fields = "__all__"

class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = "__all__"

# USER REGISTER FORM
class UserRegisterForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password']




# DEPARTMENT FORM
class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = '__all__'



# SUBMISSION FORM
class SubmissionForm(forms.ModelForm):

    class Meta:
        model = Submission
        fields = ['assignment', 'file']


# NOTIFICATION FORM
class NotificationForm(forms.ModelForm):

    class Meta:
        model = Notification
        fields = ['title', 'message']