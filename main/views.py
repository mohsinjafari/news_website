from django.shortcuts import render, get_object_or_404
from .models import *
from django.contrib import messages
# Create your views here.

# Home view
def home_view(request):
    first_news = News.objects.first()
    three_news = News.objects.all()[1:4]
    categories = Category.objects.all()
    return render(request, "main/home.html", {
        "first_news" : first_news,
        "three_news" : three_news,
        "categories" : categories 
    })

# All News
def all_news_view(request):
    all_news = News.objects.all()
    return render(request, "main/all_news.html", {"all_news" : all_news})


# News detail View

def news_detail_view(request, id):
    news = get_object_or_404(News, id = id)
    comments = news.comments.filter(status = True)
    related_news = News.objects.filter(category = news.category).exclude(id = id)
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        detail = request.POST["detail"]
        Comment.objects.create(detail=detail, name=name, email=email, news= news)
        messages.success(request, "Comment is submited and its now under checking")

    return render(request, "main/news_detail.html", {"news" : news, "related_news" : related_news, "comments" : comments})

def all_category_view(request):
    categories = Category.objects.all()
    return render(request, "main/all_category.html", {"categories" : categories})


def category_all_news_view(request, id):
    category = get_object_or_404(Category, id = id)
    all_news = News.objects.filter(category = category)
    return render(request, "main/all_news.html", {"all_news" : all_news})