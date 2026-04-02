from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm, WellnessForm

def dashboard(request):
    tasks = Task.objects.filter(completed=False).order_by('due_date')
    return render(request, 'companion/dashboard.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'companion/add_task.html', {'form': form})

def wellness_checkin(request):
    if request.method == 'POST':
        form = WellnessForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = WellnessForm()
    return render(request, 'companion/wellness.html', {'form': form})

# Create your views here.
