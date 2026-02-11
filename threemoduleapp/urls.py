from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('student_signup',views.student_signup, name="student_signup"),
    path('loginpage',views.loginpage,name="loginpage"),
    path('teacher_signup',views.teacher_signup,name="teacher_signup"),
    path('add_teacher',views.add_teacher,name="add_teacher"),
    path('add_student',views.add_student,name="add_student"),

    # admin pages
    path('adminpanel',views.adminpanel,name="adminpanel"),

    path('table_details',views.table_details,name="table_details"),
    path('login1',views.login1,name="login1"),


    path('logout', views.user_logout, name="logout"),
    path('approve/<int:k>',views.approve,name="approve"),
    path('disapprove/<int:k>',views.disapprove,name="disapprove"),
    path('teacherpanel',views.teacherpanel,name="teacherpanel"),
    path('studentpanel',views.studentpanel,name="studentpanel"),
    path('reset_password',views.reset_password,name="reset_password"),
    path('reset',views.reset,name="reset")

]