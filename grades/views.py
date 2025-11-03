from django.shortcuts import render, redirect
from .models import Student

from django.shortcuts import render

def home(request):
    return render(request, 'grades/home.html')


def student_list(request):
    students = Student.objects.all()
    return render(request, 'grades/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        roll_number = request.POST['roll_number']
        english = int(request.POST['english'])
        math = int(request.POST['math'])
        science = int(request.POST['science'])
        social = int(request.POST['social'])
        computer = int(request.POST['computer'])

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            english=english,
            math=math,
            science=science,
            social=social,
            computer=computer
        )
        return redirect('grades:student_list')

    return render(request, 'grades/add_student.html')

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('grades:student_list') 