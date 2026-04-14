from django.shortcuts import render
from django.http import HttpResponse
from .models import Question, Course, Choice, Submission

def course_details(request):
    savollar = Question.objects.all()
    return render(request, 'myapp/course_details_bootstrap.html', {'savollar': savollar})

def home(request):
    return HttpResponse("Xush kelibsiz!")

def questions_list(request):
    savollar = Question.objects.all()
    return render(request, 'myapp/questions.html', {'savollar': savollar})