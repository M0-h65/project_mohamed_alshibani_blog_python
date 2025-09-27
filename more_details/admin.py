from django.contrib import admin
from .models import MoreDetail

@admin.register(MoreDetail)
class MoreDetailAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'image']

