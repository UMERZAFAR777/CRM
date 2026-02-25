from django.http import HttpRequest,HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from student.models import Student

# Create your views here.

def adminpanel(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username = username , password = password)

        if user and user.is_superuser:
            login(request,user)
            messages.success(request,'Admin login Sucessfully....!')
            return redirect ('adminhome')
        else:
            messages.success(request,'There was a error or You are not a admin...!')
            return redirect ('adminpanel')
        


    return render (request,'adminpanel.html')



def adminhome(request):
    student = Student.objects.all()
    data = {
        'student':student
    }
    return render (request,'adminhome.html',data)



def adminsignup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        password1 = request.POST.get('password1')


        if password != password1:
            messages.success(request,'Password Doesnt Matched...!')
            return redirect ('adminsignup')

        if User.objects.filter(username = username).exists():
            messages.success(request,'Username is Already Exists...!')
            return redirect ('adminsignup')


        user = User.objects.create_user(username=username,password=password)
        user.is_staff = True
        user.is_superuser = True

        user.save()

        messages.success(request,'Admin Account Created Successfully...!')

        return redirect ('adminpanel')


    return render (request,'adminsignup.html')
