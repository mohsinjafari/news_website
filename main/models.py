from django.db import models

# Create your models here.

# model category

class Category(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="categories_images")

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = "Category"
    

class News(models.Model):
    category = models.ForeignKey(Category, on_delete= models.CASCADE, related_name= "news")
    title = models.CharField(max_length= 200)
    detail = models.TextField()
    image = models.ImageField(upload_to="news_images")
    created_at = models.DateTimeField(auto_now_add= True)

    class Meta:
        verbose_name_plural = "News"


class Comment(models.Model):
    news = models.ForeignKey(News, on_delete= models.CASCADE, related_name="comments")
    detail = models.TextField()
    status = models.BooleanField(default= False)
    name = models.CharField(max_length=200)
    email = models.EmailField()



    def __str__(self):
        return self.detail