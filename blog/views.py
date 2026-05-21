from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Article, Tag
from .forms import FeedbackForm, ArticleForm, CommentForm


def index(request):
    articles = Article.objects.all()
    context = {'title': 'Главная страница', 'articles': articles}
    return render(request, 'blog/article_list.html', context)


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    comment_form = CommentForm()
    return render(request, 'blog/article_detail.html', {'article': article, 'comment_form': comment_form})


@login_required
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            form.save_m2m()
            messages.success(request, 'Статья успешно опубликована!')
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm()
    return render(request, 'blog/article_form.html', {'form': form, 'title': 'Новая статья'})


@login_required
def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статья обновлена.')
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    return render(request, 'blog/article_form.html', {'form': form, 'title': 'Редактировать статью'})


@login_required
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.author != request.user:
        return redirect('article_detail', pk=pk)
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Статья удалена.')
        return redirect('article_list')
    return render(request, 'blog/article_confirm_delete.html', {'object': article})


@login_required
def add_comment(request, pk):
    article = get_object_or_404(Article, pk=pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.article = article
        comment.author = request.user
        comment.save()
        messages.success(request, 'Комментарий добавлен.')
    else:
        messages.error(request, 'Ошибка при добавлении комментария.')
    return redirect('article_detail', pk=pk)


def tag_articles(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    articles = Article.objects.filter(tags=tag)
    return render(request, 'blog/article_list.html', {'articles': articles, 'tag': tag})


def about(request):
    return render(request, 'blog/about.html')


def contact_view(request):
    form = FeedbackForm(request.POST or None)
    if form.is_valid():
        print(form.cleaned_data)
        messages.success(request, 'Ваше сообщение отправлено!')
        return redirect('article_list')
    return render(request, 'blog/contact.html', {'form': form})


class RegisterView(CreateView):
    template_name = 'registration/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, 'Аккаунт создан. Войдите, чтобы продолжить.')
        return super().form_valid(form)
