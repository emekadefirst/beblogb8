from django.contrib import admin
from .models import Category, Image, Article



class CartegoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']
    readonly_fields = ['created_at', 'id']


class ArticleAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'created_at']
    search_fields = ['title', 'content', 'category']
    list_filter = ['created_at', 'category']

admin.site.register(Category, CartegoryAdmin)
admin.site.register(Image) 
admin.site.register(Article, ArticleAdmin)