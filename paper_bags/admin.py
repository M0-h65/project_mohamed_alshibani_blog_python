from django.contrib import admin
from .models import PaperBag, Print

@admin.register(PaperBag)
class PaperBagAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'image']

@admin.register(Print)
class PrintAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'image']

