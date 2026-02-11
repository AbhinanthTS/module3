import random
from django.shortcuts import render,redirect
from.models import CustomUser,Teacher,Student
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout as user_logout
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.hashers import check_password

# Create your views here.
def student_signup(request):
    return render(request,'student_signup.html')

def home(request):
    return render(request,'home.html')
def loginpage(request):
    return render(request,'login.html')
def studentpanel(request):
    return render(request,'studentpanel.html')

def teacherpanel(request):
    return render(request,'teacherpanel.html')

def login1(request):
    if request.method=='POST':
      username=request.POST['username']
      password=request.POST['password']
      user=authenticate(username=username,password=password)
      if user is not None:
          if user.user_type =='1':
            login(request,user)
            return redirect("adminpanel")
          elif user.user_type == '2':
              login(request,user)
              return redirect('teacherpanel')
          
          elif user.user_type == '3':
              login(request,user)
              return redirect('studentpanel')
      
      
      else:
          messages.info(request,'Invalid username or password!')
          return redirect('loginpage')
    

# admin
def adminpanel(request):
    unapprover_count=CustomUser.objects.filter(status=0).count()
    count=unapprover_count-1
    return render(request,'adminpanel.html',{'unapprover_count':count})


# approved and unapproved
def table_details(request):
    users=CustomUser.objects.filter(~Q(user_type='1'))
    unapproved_count=CustomUser.objects.filter(status=0).count()
    count=unapproved_count-1
    print(count)
    return render(request,'approve&disapprove.html',{'users':users,'unapproved_count':count})

def approve(request,k):
    usr = CustomUser.objects.get(id=k)
    usr.status = 1
    usr.save()

    if usr.user_type == '2':
        tea= Teacher.objects.get(user=k)
        password=str(random.randint(100000,999999))
        print(password)
        usr.set_password(password)
        usr.save()

        send_mail('admin approved',f'username:{usr.username}\npassword:{password}',settings.EMAIL_HOST_USER,[usr.email])
        messages.info(request,'Teacher approve')

    elif usr.user_type == '3':
        stu=Student.objects.get(user=k)
        password=str(random.randint(100000,999999))
        
        usr.set_password(password)
        usr.save()
        send_mail('admin approved',f'username:{usr.username}\npassword:{password}',settings.EMAIL_HOST_USER,[usr.email])
        messages.info(request,'Student approve')

    return redirect('table_details')




def disapprove(request, k):
    usr = CustomUser.objects.get(id=k)

    if usr.user_type == '2':  # Teacher
        Teacher.objects.filter(user=usr).delete()

    elif usr.user_type == '3':  # Student
        Student.objects.filter(user=usr).delete()

    usr.delete()  
    messages.info(request, 'User disapproved')
    return redirect('table_details')



def teacher_signup(request):
    return render(request,'teacher_signup.html')


def add_teacher(request):
    if request.method=='POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        age=request.POST['age']
        contact=request.POST['pho']
        email=request.POST['email']
        user_type=request.POST['text']
        sel1=request.POST['sel']
        image=request.FILES.get('file')
        try:
            age = int(age)
        except ValueError:
            messages.error(request, 'Invalid age. Please enter a number.')
            return redirect('teacher_signup')

        # Check username already exists
        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,'Username already exists. Please choose another')
            return redirect('teacher_signup')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,'Email already exists')
            return redirect('teacher_signup')
        
        if not email.endswith('.com'):
            messages.success(request,'Invalid Email.')
            return redirect('teacher_signup')

        user=CustomUser.objects.create_user(username=username,first_name=first_name,last_name=last_name,email=email,user_type=user_type)
        user.save()

        teacher=Teacher(user=user,course=sel1,Age=age,phone_number=contact,Image=image)
        teacher.save()
        messages.success(request,'Registration Successful! Plase wait a second for admin approval')
        return redirect('teacher_signup')
    return redirect('loginpage')


def add_student(request):
    if request.method=='POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        age=request.POST['age']
        contact=request.POST['pho']
        email=request.POST['email']
        user_type=request.POST['text']
        sel1=request.POST['sel']
        image=request.FILES.get('file')
        try:
            age = int(age)
        except ValueError:
            messages.error(request, 'Invalid age. Please enter a number.')
            return redirect('teacher_signup')

        # Check username already exists
        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,'Username already exists. Please choose another')
            return redirect('teacher_signup')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,'Email already exists')
            return redirect('teacher_signup')
        
        if not email.endswith('.com'):
            messages.success(request,'Invalid Email.')
            return redirect('teacher_signup')

        user=CustomUser.objects.create_user(username=username,first_name=first_name,last_name=last_name,email=email,user_type=user_type)
        user.save()

        student=Student(user=user,course=sel1,Age=age,phone_number=contact,Image=image)
        student.save()
        messages.success(request,'Registration Successful! Plase wait a second for admin approval')
        return redirect('student_signup')
    return redirect('loginpage')


def user_logout(request):
    logout(request)
    return redirect('loginpage')
def reset_password(request):
    return render(request,'reset_password.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import CustomUser

def reset(request):
    if request.method == 'POST':
        current_pwd = request.POST['current_password']
        pas = request.POST['new_password']
        cpas = request.POST['confirm_password']
        usr = request.user.id

        tsr = CustomUser.objects.get(id=usr)

        if not check_password(current_pwd, tsr.password):
            messages.error(request, 'Current password is incorrect')
            return redirect('reset_password')

        if pas != cpas:
            messages.error(request, 'New password and confirm password do not match')
            return redirect('reset_password')

        # Password validation
        if len(pas) < 6 or \
           not any(char.isupper() for char in pas) or \
           not any(char.isdigit() for char in pas) or \
           not any(char in '!@#$%^&*()_+-[]{}|:;,.<>?/~`' for char in pas):
            messages.error(request, 'Password must be at least 6 characters, include uppercase, digit, and special character')
            return redirect('reset_password')

        # Update password
        tsr.set_password(pas)
        tsr.save()
        messages.success(request, 'Password changed successfully')
        return redirect('loginpage')

    # GET request → show reset form
    return render(request, 'reset_password.html')

