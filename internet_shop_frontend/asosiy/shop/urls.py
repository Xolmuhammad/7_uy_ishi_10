from django.urls import path
from .views import (
    index, product_detail, add_to_cart,
    checkout, create_checkout_session,
    success_view, cancel_view
)

urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('checkout/', checkout, name='checkout'),
    path('payment/', create_checkout_session, name='payment'),
    path('success/', success_view, name='success'),
    path('cancel/', cancel_view, name='cancel'),
]