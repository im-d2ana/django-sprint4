from django.shortcuts import render, get_object_or_404
from blog.models import Post, Category
from django.utils import timezone


def get_published_posts():
    return Post.objects.filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )


def index(request):
    template = 'blog/index.html'
    post_list = get_published_posts().select_related(
        'location'
    ).select_related(
        'category'
    ).order_by('-pub_date')[:5]
    context = {'post_list': post_list}
    return render(request, template, context)


def post_detail(request, id):
    template = 'blog/detail.html'
    post = get_object_or_404(
        get_published_posts(),
        pk=id,
    )
    context = {'post': post}
    return render(request, template, context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    post_list = get_published_posts().select_related(
        'category', 'location'
    ).filter(
        category=category
    ).order_by('-pub_date')
    context = {'ategory': category, 'post_list': post_list}
    return render(request, template, context)
