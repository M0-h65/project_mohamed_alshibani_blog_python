from django.urls import path
from . import views

urlpatterns = [
	path('', views.paper_bags_list, name='paper_bags_list'),
	path('<int:pk>/', views.paper_bags_detail, name='paper_bags_detail'),
]
