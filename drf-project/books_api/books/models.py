from django.db import models




class Book(models.Model):
    title = models.CharField('Назва', max_length=255)
    author = models.CharField('Автор', max_length=255)
    year_published = models.PositiveIntegerField('Рік видання')
    pages = models.PositiveIntegerField('Кількість сторінок')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Meta:
    ordering = ['-created_at']
    verbose_name = 'Книга'
    verbose_name_plural = 'Книги'


def __str__(self):
    return f"{self.title} — {self.author} ({self.year_published})"