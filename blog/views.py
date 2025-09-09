from django.shortcuts import render, get_object_or_404
from .models import Article

# Create your views here.



def index(request):
    articles = Article.objects.all() 
    return render(request, 'index.html', {'articles': articles})


def detail(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, 'detail.html', {'article': article})