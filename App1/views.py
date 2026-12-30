from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from .models import Student
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer
from .forms import StudentForm
from django.contrib import messages
@login_required
def home(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        rollno = request.POST.get('rollno')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            rollno=rollno,
            course=course
        )

        return redirect('home')

    students = Student.objects.all()

    return render(request, 'home.html', {
        'students': students
    })

@login_required
def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.rollno = request.POST.get('rollno')
        student.course = request.POST.get('course')

        student.save()
        return redirect('home')

    return render(request, 'update.html', {
        'student': student
    })

@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(request, 'delete.html', {
        'student': student
    })

@login_required
def student_form(request):

    if request.method == 'POST':

        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('home')

    else:
        form = StudentForm()

    return render(request, 'student_form.html', {
        'form': form
    })
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })
@login_required
def about(request):
    return render(request, 'about.html')


@login_required
def contact(request):
    return render(request, 'contact.html')

@api_view(['GET', 'POST'])
def student_api(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
@api_view(['GET'])
def single_student_api(request, id):
    student = get_object_or_404(Student, id=id)
    serializer = StudentSerializer(student)
    return Response(serializer.data)
@api_view(['PUT'])
def update_student_api(request, id):
    student = get_object_or_404(Student, id=id)

    serializer = StudentSerializer(student, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_student_api(request, id):
    student = get_object_or_404(Student, id=id)

    student.delete()

    return Response(
        {"message": "Student deleted successfully"}
    )
@api_view(['PATCH'])
def partial_update_student_api(request, id):
    student = get_object_or_404(Student, id=id)

    serializer = StudentSerializer(
        student,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)
from rest_framework.viewsets import ModelViewSet

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filterset_fields = ['name', 'course', 'rollno']
    search_fields = ['name', 'course']