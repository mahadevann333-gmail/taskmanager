from django.shortcuts import render


def home(request):
    return render(request, 'task/home.html')


def about(request):
    return render(request, 'task/about.html')