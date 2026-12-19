from django.urls import path
from .views import *

urlpatterns = [
    path('add_address/',add_address, name='add_address'),
    path('address_page/',address_page, name='address_page'),
    path('address_remove/<int:pk>',address_remove, name='address_remove'),
    path('update_address/<int:pk>',update_address, name='update_address'),
    path('orders_page/',orders_page, name='orders_page'),
    path('check_out/',check_out, name='check_out'),
    path('place_order/',place_order, name='place_order'),
    path('order_success/<int:pk>',order_success, name='order_success'),
    path('order_details/<int:pk>',order_details, name='order_details'),
]