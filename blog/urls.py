from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='article_list'),
    path('about/', views.about, name='about'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('article/new/', views.article_create, name='article_create'),
    path('article/<int:pk>/edit/', views.article_update, name='article_update'),
    path('article/<int:pk>/delete/', views.article_delete, name='article_delete'),
    path('article/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('contact/', views.contact_view, name='contact'),
    path('tag/<int:pk>/', views.tag_articles, name='tag_articles'),
]
