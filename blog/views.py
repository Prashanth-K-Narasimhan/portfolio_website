from django.shortcuts import render, get_object_or_404
from .models import Post

def post_list(request):
    # Only fetch posts that are published, ordered by newest
    posts = Post.objects.filter(status='published').prefetch_related('tags').order_by('-created_at')
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, slug):
    # Try to find the post by its slug, or return a 404 Not Found error
    post = get_object_or_404(Post, slug=slug, status='published')
    return render(request, 'blog/post_detail.html', {'post': post})
