"""
URL configuration for data_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from api import*
from .views import*

urlpatterns = [
    path('Register/', RegisterListCreateView.as_view(), name='Register'),
    path('Register/<int:pk>/', RegisterRetrieveUpdateDeleteView.as_view(), name='Register'),
    path('Login/', LoginListCreateView.as_view(), name='Login'),
    path('Login/<int:pk>/', LoginRetrieveUpdateDeleteView.as_view(), name='Login'),
    path('Product/', ProductListCreateView.as_view(), name='Product'),
    path('Product/<int:pk>/', ProductRetrieveUpdateDeleteView.as_view(), name='Product'),
    path('Wishlist/', WishlistListCreateView.as_view(), name='Wishlist'),
    path('Wishlist/<int:pk>/', WishlistRetrieveUpdateDeleteView.as_view(), name='Wishlist'),
    path('Cart/', CartListCreateView.as_view(), name='Cart'),
    path('Cart/<int:pk>/', CartRetrieveUpdateDeleteView.as_view(), name='Cart'),
]
