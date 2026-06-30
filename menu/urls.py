"""
Menu App - URL Configuration
"""
from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('api/menu/', views.menu_api, name='menu_api'),
]
