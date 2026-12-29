from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_basket, name = 'view_basket'),
    path('add/<int:product_id>/', views.add_to_basket, name = 'add_to_basket'),
    path('update/<int:product_id>/', views.update_basket, name = 'update_basket'),
    path('remove/<int:product_id>/', views.remove_from_basket, name = 'remove_from_basket'),
]