"""Страницы ленты, публикации и категории."""

from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

INDEX_POST_LIMIT = 5


def published_posts(queryset):
    """Отобрать вышедшие публикации из опубликованных категорий."""
    return queryset.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    ).select_related('author', 'category', 'location')


def index(request):
    """Показать пять последних опубликованных записей."""
    return render(
        request,
        'blog/index.html',
        {'post_list': published_posts(Post.objects.all())[:INDEX_POST_LIMIT]},
    )


def post_detail(request, id):
    """Показать опубликованную запись по идентификатору."""
    post = get_object_or_404(published_posts(Post.objects.all()), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Показать опубликованную категорию и все её видимые записи."""
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    return render(
        request,
        'blog/category.html',
        {
            'category': category,
            'post_list': published_posts(category.posts.all()),
        },
    )
