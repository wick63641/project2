from django.urls import path
from .views import *

urlpatterns = [
    path('register',register, name='register'),
    path('login_',login_,name='login_'),
    path('logout_',logout_,name='logout_'),
    path('profile',profile,name='profile'),
    path('reset_password',reset_password,name='reset_password'),
    path('forgot_password',forgot_password,name='forgot_password'),
    path('update',update,name='update'),
]