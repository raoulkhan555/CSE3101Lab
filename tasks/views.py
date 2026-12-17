from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import TodoForm
from .models import Todo

def task_list(request):
    return render(request, "tasks/task_list.html", {"tasks": Todo.objects.all()})

def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})

def task_create(request):
    form = TodoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        messages.success(request, "Task created successfully.")
        return redirect("task_detail", pk=task.pk)
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Create task"})

def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    form = TodoForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task updated successfully.")
        return redirect("task_detail", pk=task.pk)
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Edit task"})

def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})

@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("task_detail", pk=task.pk)
