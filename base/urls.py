from django.urls import path
from .views import *

urlpatterns = [
    path('',home, name='home'),
    path('view_prod/<int:pk>/',view_prod,name='view_prod')
]