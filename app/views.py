from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def index(request):
    stds=Students.objects.all()
    
    return render(request,'index.html',{'stds':stds})

def addStudent(request):
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        age=request.POST['age']
        course=request.POST['course']
        data=Students.objects.create(name=name,email=email,age=age,course=course)
        data.save()
        return redirect(index)
    return render(request,'addstudent.html')


def editStudents(request,pk):
    std=Students.objects.get(pk=pk)
    if request.method=='POST':
      name=request.POST['name']
      email=request.POST['email']
      age= request.POST['age']
      course= request.POST['course']
      Students.objects.filter(pk=pk).update(name=name,email=email,age=age,course=course)
      return redirect(index)
    return render(request,'editstudents.html',{'std':std})



def deleteStudents(request,pk):
    Students.objects.get(pk=pk).delete()
    return redirect(index)