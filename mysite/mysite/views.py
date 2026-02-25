from django.http import HttpRequest,HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from student.models import Student


def home(request):
    student = Student.objects.all()
    
    data = {
        'student':student
    }
    return render (request,'home.html',data)


def index(request):
    if request.method == "POST":
        email_or_username = request.POST.get('email_or_username')
        password = request.POST.get('password')

        user = None

        try:
            
            user_obj = User.objects.get(email=email_or_username)
            user = authenticate(request, username=user_obj.username, password=password)
        
        except User.DoesNotExist:
            
            user = authenticate(request, username=email_or_username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successfully!')
            return redirect('home')
        else:
            messages.error(request, 'There was an error, please try again!')
            return redirect('index')

    return render(request, 'index.html')






def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password1 = request.POST.get('password1')

        if password != password1:
            messages.success (request,"Password Doesnt Match...!")
            return redirect ('signup')
        
        if User.objects.filter(email = email).exists():
            messages.success (request,"Email Already Used...!")
            return redirect ('signup')
        
        if User.objects.filter(username = username).exists():
            messages.success (request,"Username Already Used...!")
            return redirect ('signup')
        
        user = User.objects.create_user(username= username , email= email , password= password)

        messages.success (request,"Account Create Successfully...!")

        return redirect ('index')

    return render (request,'signup.html')

def aslogout(request):
    logout(request,)
    messages.success(request,'Logout Successfully....!')
    return redirect ('index')


def studentdetail(request,id):
    students = Student.objects.get(id = id)
    data = {
        'students':students,
    }
    return render (request,'studentdetail.html',data)


def addstudent(request):
    if request.method == "POST":
        name = request.POST.get('name')
        city = request.POST.get('city')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        eu = Student(name = name,phone = phone,city = city , email = email)
        eu.save()
        messages.success (request,'Student Add Successfully.....!')
        return redirect ('home')
        
    return render (request,'addstudent.html')



def editstudent(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
       
        student.name = request.POST.get('name', student.name)
        student.email = request.POST.get('email', student.email)
        student.city = request.POST.get('city', student.city)
        student.phone = request.POST.get('phone', student.phone)
        student.save()
        messages.success(request,'Edit Record Successfully....!')
        return redirect('studentdetail', id=student.id)

    data = {
        'student': student
    }
    return render(request, 'editstudent.html', data)





def delete(request,id):
    student = Student.objects.get(id = id)
    student.delete()
    messages.success (request,'Delete Record Successfully.......!')
    return redirect ('home')
    
