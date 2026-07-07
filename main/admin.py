from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'nom', 'muallif', 'narx', 'yil']
    list_filter = ['yil']
    search_fields = ['nom', 'muallif']
    ordering = ['id']