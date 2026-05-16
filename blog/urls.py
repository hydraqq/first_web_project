from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='article_list'),
    path('about/', views.about, name='about'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('contact/', views.contact_view, name='contact'),
]
