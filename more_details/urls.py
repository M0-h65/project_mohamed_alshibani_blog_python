from django.urls import path
from . import views

urlpatterns = [
    path('', views.more_details_list, name='more_details_list'),
    path('<int:pk>/', views.more_details_detail, name='more_details_detail'),
]
