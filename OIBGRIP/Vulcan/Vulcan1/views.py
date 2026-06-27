from django.shortcuts import render
from django.shortcuts import redirect
import datetime
from .models import Student
from .forms import demostudentForm
from .models import StudentModelView
from django.http import HttpResponse
# Create your views here.
def studentview1(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        student = Student(name=name, age=age, email=email)
        student.save()
        return redirect('datastudent')
    else:
        return render(request, 'datastudent.html')

def showallstudents(request):
    students = Student.objects.all()
    return render(request, 'allStudents.html', {'students': students})

def editdata(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        student = Student.objects.get(id=student_id)
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.save()
        return redirect('allStudents')
    else:
        students = Student.objects.all()
        return render(request, 'editdata.html', {'students': students})

def demostudentform(request):
    if request.method=='POST':
        form = demostudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('demostudentform')
    else:
        form=demostudentForm()
    return render(request,'demostudentform.html',{'form':form})

def StudentModelView(request):
    if request.method == 'POST':
        form = StudentModelView(request.POST)
        if form.is_valid():
            form.save()
            return redirect('StudentModelView')
        else:
            return HttpResponse("Form is not valid")
    else:
        form = StudentModelView()
        return render(request, 'StudentModelView.html', {'form': form})



