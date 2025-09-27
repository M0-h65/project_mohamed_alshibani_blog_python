from django.urls import path
from . import views

urlpatterns = [
	path('', views.cloth_bags_list, name='cloth_bags_list'),
	path('<int:pk>/', views.cloth_bags_detail, name='cloth_bags_detail'),
]
