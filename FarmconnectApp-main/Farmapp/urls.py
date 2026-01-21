from django.urls import path
from . import views

urlpatterns = [
    # Home Page
    path('', views.home, name='home'),

    # Admin (Farmer) Authentication
    path('signupadmin/', views.signupadmin, name='signupadmin'),
    path('loginadmin/', views.loginadmin, name='loginadmin'),

    # Farmer Pages
    path('farmerpage/', views.farmerpage, name='farmerpage'),
    path('display_crops/', views.display_crops, name='display_crops'),
    path('update_crop/<int:crop_id>/', views.update_crop, name='update_crop'),
    path('delete_crop/<int:crop_id>/', views.delete_crop, name='delete_crop'),

    # Consumer Authentication
    path('signupconsumer/', views.signupconsumer, name='signupconsumer'),
    path('loginconsumer/', views.loginconsumer, name='loginconsumer'),

    # Consumer Pages
    path('display_farmer_crops/', views.display_farmer_crops, name='display_farmer_crops'),
    path('add_to_cart/<int:crop_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove_from_cart/<int:cart_item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('view_cart/', views.view_cart, name='view_cart'),
    path('farmer_details/<int:crop_id>/', views.view_farmer_details, name='view_farmer_details'),
]
