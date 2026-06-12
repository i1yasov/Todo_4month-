from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm

def task_list(request):

    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        

    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'todo/task_list.html', {'tasks': tasks})



def task_detail(request, pk):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'todo/task_detail.html', {'task': task})


def task_create(request):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user 
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'todo/task_form.html', {'form': form, 'title': 'Создать задачу'})


def task_edit(request, pk):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todo/task_form.html', {'form': form, 'title': 'Редактировать задачу'})


def task_delete(request, pk):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'todo/task_delete.html', {'task': task})



def task_toggle(request, pk):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')
        
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed 
    return redirect('task_list')