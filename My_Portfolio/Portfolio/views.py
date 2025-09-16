from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from .models import Portfolio
from .forms import ProjectForm
from django.core.mail import send_mail



# Create your views here.

def home(request):
    query = request.GET.get('q')
    if query:
        projects = Portfolio.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)|
            Q(created_by__username__icontains=query)
        ).order_by('-uploaded_on')
    else:
        projects = Portfolio.objects.all(). order_by('-uploaded_on')
    return render(request, 'portfolio/home.html', {'projects': projects})

@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            return redirect('Portfolio:home')
    else:
        form = ProjectForm()
    return render(request,'portfolio/add_project.html',{'form':form} )

def my_projects(request):
    projects = request.user.portfolios.all()
    return render(request, 'portfolio/my_projects.html', {'projects': projects})

def project_detail(request, pk):
    project = get_object_or_404(Portfolio, pk=pk)
    return render(request, 'portfolio/project_details.html', {'project': project})

def my_project_detail(request, pk):
    project = get_object_or_404(Portfolio, pk=pk)
    return render(request, 'portfolio/my_project_details.html', {'project': project})

def contact_creator(request, pk):
    project = get_object_or_404(Portfolio, pk=pk)
    creator = project.created_by

    if request.method == "POST":
        message = request.POST.get("message")

        if message:
            subject = f"Message about your project: {project.title}"
            full_message = f"""
Hi {creator.username},

{request.user.username} has contacted you regarding your project:

"{message}"

You can reply to them at: {request.user.email}
"""

            send_mail(
                subject,
                full_message,
                settings.DEFAULT_FROM_EMAIL,    # sender (your Gmail)
                [creator.email],                # receiver (project owner)
                fail_silently=False,
            )

            return redirect('Portfolio:project_detail', pk=pk)

    return render(request, 'portfolio/contact_creator.html', {'project': project})

@login_required
def edit_project(request, pk):
    project = get_object_or_404(Portfolio, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('Portfolio:my_projects')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/edit_project.html', {'form': form})

@login_required
def delete_project(request, pk):
    project = get_object_or_404(Portfolio, pk=pk, created_by=request.user)
    if request.method == 'POST':
        project.delete()
        return redirect('Portfolio:my_projects')
    return render(request, 'portfolio/confirm_delete.html', {'project': project})