from rest_framework import viewsets, filters
from .models import Book
from .serializers import BookSerializer




class BookViewSet(viewsets.ModelViewSet):
    """
    ViewSet для Book: list, create, retrieve, update, partial_update, destroy
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author']
    ordering_fields = ['year_published', 'pages', 'title']
    ordering = ['-created_at']