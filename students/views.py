from django.shortcuts import render, redirect
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, "home.html", {"students": students})

def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        course = request.POST.get("course")
        Student.objects.create(name=name, age=age, course=course)
        return redirect("/")
    return render(request, "add.html")

def edit_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.course = request.POST.get("course")
        student.save()
        return redirect("/")
    return render(request, "edit.html", {"student": student})

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("/")
