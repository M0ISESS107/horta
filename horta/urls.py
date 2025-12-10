from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_page, name='login'),
    path('canteiros/', views.canteiros, name='canteiros'),
    path('mutiroes/', views.mutiroes, name='mutiroes'),
    path('producoes/', views.producoes, name='producoes'),
    path('relatorios/', views.relatorios, name='relatorios'),
    
]
