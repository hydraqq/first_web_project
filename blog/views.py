from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import FeedbackForm, ArticleForm


def index(request):
    articles = Article.objects.all()
    context = {'title': 'Главная страница', 'articles': articles}
    return render(request, 'blog/article_list.html', context)


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'blog/article_detail.html', {'article': article})


def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save()
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm()
    return render(request, 'blog/article_form.html', {'form': form, 'title': 'Новая статья'})


def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    return render(request, 'blog/article_form.html', {'form': form, 'title': 'Редактировать статью'})


def about(request):
    return render(request, 'blog/about.html')


def contact_view(request):
    form = FeedbackForm(request.POST or None)
    if form.is_valid():
        print(form.cleaned_data)
        return redirect('article_list')
    return render(request, 'blog/contact.html', {'form': form})
