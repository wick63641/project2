from django.urls import path
from .views import *

urlpatterns = [
    path('add_to_cart/<int:pk>',add_to_cart, name='add_to_cart'),
    path('cart_page/', cart_page, name='cart_page'),
    path('remove_cart/<int:pk>', remove_cart, name='remove_cart'),
    path('plus/<int:pk>', plus, name='plus'),
    path('minus/<int:pk>', minus, name='minus'),
]