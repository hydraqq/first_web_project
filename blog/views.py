from django.shortcuts import render, get_object_or_404
from .models import Article


def index(request):
    articles = Article.objects.all()
    context = {'title': 'Главная страница', 'articles': articles}
    return render(request, 'blog/article_list.html', context)


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'blog/article_detail.html', {'article': article})


def about(request):
    context = {'welcome_text': 'Добро пожаловать в TechBlog!'}
    return render(request, 'blog/about.html', context)
