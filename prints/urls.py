from django.urls import path
from . import views

urlpatterns = [
    path('', views.prints_list, name='prints_list'),
    path('<int:pk>/', views.prints_detail, name='prints_detail'),
    # ...existing code...
]

