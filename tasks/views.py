from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    todos = Todo.objects.all()
    return render(request, 'tasks/todo_list.html', {'todos': todos})


def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks:list')
    else:
        form = TodoForm()
    return render(request, 'tasks/todo_form.html', {'form': form, 'action': 'Create'})


def todo_detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    return render(request, 'tasks/todo_detail.html', {'todo': todo})


def todo_update(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('tasks:list')
    else:
        form = TodoForm(instance=todo)
    return render(request, 'tasks/todo_form.html', {'form': form, 'action': 'Update'})


def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
        return redirect('tasks:list')
    return render(request, 'tasks/todo_confirm_delete.html', {'todo': todo})
