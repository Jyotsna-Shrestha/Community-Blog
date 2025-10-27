from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Tag
from django.utils.text import slugify
from . import forms


def post_list(request):
    posts = Post.objects.filter(published = True).order_by('-created_at')
    tags = Tag.objects.all()
    return render(request, 'app_blog/post_list.html', {'posts': posts, 'tags': tags})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.order_by('-created_at')

    if request.method == 'POST' and request.user.is_authenticated:
        content = request.POST.get('content')
        if content:
            Comment.objects.create(post=post, author=request.user, content=content)
            return redirect('app_blog:post_detail', slug=slug)

    return render(request, 'app_blog/post_detail.html', {
        'post': post,
        'comments': comments
    })

@login_required
def post_create(request):
    tags = Tag.objects.all()

    if request.method == 'POST':
        form = forms.CreatePostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.slug = slugify(post.title)
            post.published = 'published' in request.POST
            post.save()

            selected_tags = request.POST.getlist('tags')
            post.tags.set(selected_tags)
            post.save()
            return redirect('app_blog:post_list')
    else:
        form = forms.CreatePostForm()

    return render(request, 'app_blog/post_create.html', {'tags': tags, 'form': form})
