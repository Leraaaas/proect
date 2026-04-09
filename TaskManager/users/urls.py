from django.urls import path
from .views import (
    user_login,
    user_logout,
    user_register,
    password_reset_request,
    set_new_password)

urlpatterns = [
    path('',user_login,name='login'),
    path('logout/',user_logout,name='logout'),
    path('register/',user_register,name='register'),
    path('recover-password/',password_reset_request,name='password_reset'),
    path('reset-password/<str:uidb64>/<str:token>/',set_new_password,name='password_reset_confirm'),

]