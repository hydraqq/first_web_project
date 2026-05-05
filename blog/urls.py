from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='article_list'),
    path('about/', views.about, name='about'),
]
