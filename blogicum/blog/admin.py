from django.contrib import admin

from .models import Category, Location, Post


@admin.register(Category, Location, Post)
class BlogModelAdmin(admin.ModelAdmin):
    pass
