from django.contrib import admin
from .models import Print, Item, Comment

@admin.register(Print)
class PrintAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'image']

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'category']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'comment', 'created_at']


