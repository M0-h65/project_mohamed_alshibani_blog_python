from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name='product_list'),
    path("<int:pk>/", views.product_detail, name='product_detail'),
    path("cloth-bags/", views.cloth_bags_view, name='cloth_bags'),
    path("prints/", views.prints_view, name='prints'),
    path("paper-bags/", views.paper_bags_view, name='paper_bags'),
    path("more-details/", views.more_details, name='more_details'),
]
