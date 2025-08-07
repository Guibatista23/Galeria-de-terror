# filmes/views.py

from django.shortcuts import render

def galeria_terror(request):
    # O Django vai procurar o arquivo galeria.html na pasta templates/filmes/
    return render(request, 'filmes/galeria.html', {})