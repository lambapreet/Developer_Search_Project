from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from .models import Project, Tag
from .forms import ProjectForm,ReviewForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .utils import search_projects, paginator_projects

@login_required(login_url='login')
def projects(request):
    
    projects, tags = search_projects(request)
    customIndex, projects = paginator_projects(request,projects,6)
    
    
    context = {'projects': projects, 'tags': tags,'customIndex':customIndex}
    return render(request, 'projects/projects.html', context)



@login_required(login_url='login')
def single_project(request, pk):
    form = ReviewForm()
    project = get_object_or_404(Project, id=pk)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        review = form.save(commit=False)
        review.project = project
        review.object = request.user.profile
        review.save()
        
        project.getVoteCount
        
        messages.success(request,'Your review was successfully submit')
        return redirect('project', pk=project.id)
    
    context = {'project': project, 'form':form}
    return render(request, 'projects/single-project.html', context)

@login_required(login_url='login')
def createProject(request):
    profile = request.user.profile
    form = ProjectForm()

    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = profile
            project.save()
            return redirect('account')

    context = {"form": form}
    return render(request, 'projects/project_form.html', context)

@login_required(login_url='login')
def UpdateProject(request, pk):
    profile = request.user.profile
    project = get_object_or_404(Project, id=pk)
    
    if project.owner != profile and not request.user.is_staff and not request.user.is_superuser:
        return HttpResponseForbidden("You are not allowed to edit this project.")
    
    form = ProjectForm(instance=project)

    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('account')

    context = {"form": form}
    return render(request, "projects/project_form.html", context)

@login_required(login_url='login')
def delete_project(request, pk):
    profile = request.user.profile
    project = get_object_or_404(Project, id=pk)
    
    if project.owner != profile and not request.user.is_staff and not request.user.is_superuser:
        return HttpResponseForbidden("You are not allowed to delete this project.")
    
    if request.method == 'POST':
        project.delete()
        return redirect('projects')
    
    context = {'object': project}
    return render(request, 'delete_template.html', context)
