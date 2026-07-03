from django.contrib import admin
from .models import Products
# Register your models here.


@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'price')
    search_fields = ('title', 'description')
