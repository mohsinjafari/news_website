from django.contrib import admin
from .models import *
# Register your models here.


admin.site.register(Category)

class AdminNews(admin.ModelAdmin):
    list_display = ("title", "category", "created_at")
    search_fields = ("title", "detail")
    list_filter = ("category",)

admin.site.register(News, AdminNews)

class AdminComment(admin.ModelAdmin):
    list_display = ("detail", "news")

admin.site.register(Comment, AdminComment)
