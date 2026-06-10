from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import Task

def task_list(request):
    # Если пользователь авторизован — берем его задачи, иначе — вообще все задачи
    if request.user.is_authenticated:
        tasks = Task.objects.filter(user=request.user)
    else:
        tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})  # Исправлен путь

def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})  # Исправлен путь

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        
        if request.user.is_authenticated:
            current_user = request.user
        else:
            current_user = User.objects.first()
            if not current_user:
                # На случай, если база абсолютно пустая, создаем базового юзера
                current_user = User.objects.create_user(username='admin', password='1')
            
        Task.objects.create(
            title=title,
            description=description,
            user=current_user
        )
        return redirect('task_list')
        
    return render(request, 'tasks/task_form.html', {'title': 'Создание задачи'})  # Исправлен путь

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.completed = 'completed' in request.POST
        task.save()
        return redirect('task_list')
        
    return render(request, 'tasks/task_form.html', {'task': task, 'title': 'Редактирование задачи'})  # Исправлен путь

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})  # Исправлен путь

def task_toggle(request, pk):
    """Бонус: переключение выполнения прямо из списка"""
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
    return redirect('task_list')