from django.shortcuts import render
from django.db.models import Q
from newapp.models import *

# Create your views here.

def studentinformation(request):
    department = DepartmentModel.objects.all()
    students = StudentModel.objects.all()
    dept_name = request.GET.get('dept_name')
    search_data = request.GET.get('search_data')
    
    if dept_name:
        dept_name = int(dept_name)
        students = StudentModel.objects.filter(department = dept_name)
    
    if not dept_name:
        dept_name = "All information currently present"
    
    if search_data:
        students = StudentModel.objects.filter(
            Q(name__icontains=search_data) |
            Q(department__name__icontains=search_data) |
            Q(contact__icontains=search_data)
        )
        
    
    context = {
        'students': students,
        'department' : department,
        'dept_name' : dept_name,
        'search_data' : search_data,
    }
    return render(request, 'student-info.html', context)

def teacherinformation(request):
    department = DepartmentModel.objects.all()
    teachers = TeacherModel.objects.all()
    dept_name = request.GET.get('dept_name')
    search_data = request.GET.get('search_data')
    
    if dept_name:
        dept_name = int(dept_name)
        teachers = TeacherModel.objects.filter(department = dept_name)
        
    if not dept_name:
        dept_name = "All information currently present"
    
    if search_data:
        teachers = TeacherModel.objects.filter(
            Q(name__icontains=search_data) |
            Q(department__name__icontains=search_data) |
            Q(subject__icontains=search_data)
        )
    
    context = {
        'teachers' : teachers,
        'department' : department,
        'dept_name' : dept_name,
        'search_data' : search_data
    }
    return render(request, 'teacher-info.html', context)

def sample(request):
    return render(request, 'sample.html')
