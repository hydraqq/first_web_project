from django.shortcuts import render
from .models import Article


def index(request):
    articles = Article.objects.all()
    context = {
        'title': 'Главная страница',
        'articles': articles,
    }
    return render(request, 'blog/article_list.html', context)


def about(request):
    context = {'welcome_text': 'Добро пожаловать в TechBlog!'}
    return render(request, 'blog/about.html', context)
