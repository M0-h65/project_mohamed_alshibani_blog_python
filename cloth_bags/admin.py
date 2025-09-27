from django.contrib import admin
from .models import ClothBag

@admin.register(ClothBag)
class ClothBagAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'image']

