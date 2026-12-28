
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Count, Q

from .models import Project, Task
from .forms import RegisterForm, ProjectForm, TaskForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome to TaskFlow!')
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'tasks/register.html', {'form': form})


@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user).annotate(
        total_tasks=Count('tasks'),
        completed_tasks=Count(
            'tasks',
            filter=Q(tasks__status='completed')
        )
    ).order_by('-created_at')

    tasks = Task.objects.filter(
        project__owner=request.user
    ).select_related('project').order_by('-created_at')

    context = {
        'projects': projects,
        'tasks': tasks,
        'total_projects': projects.count(),
        'total_tasks': tasks.count(),
        'completed_tasks': tasks.filter(status='completed').count(),
        'pending_tasks': tasks.exclude(status='completed').count(),
    }

    return render(request, 'tasks/dashboard.html', context)


@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()

            messages.success(request, 'Project created successfully!')
            return redirect('dashboard')
    else:
        form = ProjectForm()

    return render(request, 'tasks/project_form.html', {'form': form})


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    tasks = project.tasks.all().order_by('-created_at')

    return render(request, 'tasks/project_detail.html', {
        'project': project,
        'tasks': tasks,
    })


@login_required
def create_task(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()

            messages.success(request, 'Task added successfully!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'project': project,
    })


@login_required
def update_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('project_detail', project_id=task.project.id)
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'project': task.project,
        'task': task,
    })


@login_required
@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    project_id = task.project.id
    task.delete()

    messages.success(request, 'Task deleted successfully!')
    return redirect('project_detail', project_id=project_id)


@login_required
@require_POST
def delete_project(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    project.delete()

    messages.success(request, 'Project deleted successfully!')
    return redirect('dashboard')