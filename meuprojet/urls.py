# meuprojeto/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # A URL vazia '' faz com que as URLs do app filmes sejam as principais
    path('', include('filmes.urls')),
]