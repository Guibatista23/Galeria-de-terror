# filmes/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # A URL vazia '' significa que a galeria estará na página inicial
    path('', views.galeria_terror, name='galeria_terror'),
]