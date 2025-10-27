from django.shortcuts import render

from app_blog.models import Post


def home(request):
    posts = Post.objects.order_by('-created_at')[:6]
    content = {
        'posts': posts,
    }
    return render(request, 'pages/home.html', content)

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    return render(request, 'pages/contact.html')