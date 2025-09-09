from django.db import models


class Category(models.Model):
    id = models.AutoField(primary_key=True) 
    name = models.CharField(max_length=55, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name


class Image(models.Model):
    image = models.ImageField(upload_to="blog")


class Article(models.Model):
    id = models.AutoField(primary_key=True) 
    title = models.CharField(max_length=255, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    content = models.TextField(null=True, blank=True)
    images = models.ManyToManyField(Image)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title  
