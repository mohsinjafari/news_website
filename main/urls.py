from django.urls import path
from .views import *

urlpatterns = [
    path("", home_view, name = "home"),
    path("all-news/", all_news_view, name = "all_news"),
    path("detail/<int:id>/", news_detail_view, name = "news_detail"),
    path("all-categories/", all_category_view, name = "all_category"),
    path("category-all-news/<int:id>/", category_all_news_view, name="category_all_news")
]
