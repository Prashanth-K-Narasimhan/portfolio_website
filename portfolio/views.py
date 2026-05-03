from django.shortcuts import render
from .models import Project
from blog.models import Post

def home(request):
    projects = Project.objects.filter(is_featured=True).order_by('-created_at')
    recent_posts = Post.objects.filter(status='published').order_by('-created_at')[:3]
    return render(request, 'portfolio/home.html', {'projects': projects, 'recent_posts': recent_posts})

# Keep these just in case, but they are no longer the primary navigation targets
def project_list(request):
    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'portfolio/project_list.html', {'projects': projects})

def contact(request):
    return render(request, 'portfolio/contact.html')

def experience(request):
    return render(request, 'portfolio/experience.html')
