from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from . import views 
from .views import ProductListCreateView, ProductDetailView , view_cart, add_to_cart, remove_from_cart


urlpatterns = [
    path('auth/signup/', views.signup, name='signup'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),

      # Cart
    path('cart/', view_cart, name='view-cart'),
    path('cart/add/', add_to_cart, name='add-to-cart'),
    path('cart/remove/', remove_from_cart, name='remove-from-cart'),
]
