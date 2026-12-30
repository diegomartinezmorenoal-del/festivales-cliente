from django.urls import path
from . import views

urlpatterns = [path('', views.inicio)] + [
    path(url, vista) for url, vista in [
        ('festivales/', views.festivales),
        ('festivales/mejorado/', views.festivales_mejorado),
        ('artistas/', views.artistas),
        ('patrocinadores/', views.patrocinadores),
        ('entradas/', views.entradas)]]
