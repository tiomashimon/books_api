from django.contrib import admin
from .models import Book




@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'year_published', 'pages', 'created_at')
    search_fields = ('title', 'author')
    list_filter = ('year_published',)