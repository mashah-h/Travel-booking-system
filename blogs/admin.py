from django.contrib import admin
from .models import Blog

# Register your models here.
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_published', 'is_featured', 'created_at']
    list_filter = ['is_published', 'is_featured']
    search_fields = ['title', 'content', 'author']
    prepopulated_fields = {'slug': ('title',)}