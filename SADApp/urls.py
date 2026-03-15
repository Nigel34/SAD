
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path

from SADApp import views

urlpatterns = [
    # Redirect root URL to 'home/'
    path('', lambda request: redirect('home/')),
    path('admin/', admin.site.urls),
    path('home/', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('forgot/', views.forgot, name='forgot'),

]
