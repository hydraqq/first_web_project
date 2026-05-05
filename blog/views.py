from django.shortcuts import render


def index(request):
    context = {
        'title': 'Главная страница',
        'welcome_text': 'Добро пожаловать в TechBlog!',
    }
    return render(request, 'blog/article_list.html', context)


def about(request):
    context = {'welcome_text': 'Добро пожаловать в TechBlog!'}
    return render(request, 'blog/about.html', context)
