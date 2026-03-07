from django.shortcuts import render, get_object_or_404

from .models import Post


def post_list(request):
    """
    Display a list of blog posts.
    """
    posts = Post.objects.all()
    return render(request, 'blog/list.html', {'posts': posts})


def post_detail(request, slug):
    """
    Display the details of a single blog post.
    """
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/detail.html', {'post': post})
