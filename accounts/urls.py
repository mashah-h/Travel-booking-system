from django.urls import path, include
from . import views

urlpatterns = [
    path('login', views.admin_login, name='admin_login'),
    path('logout', views.admin_logout, name='admin_logout'),
    path('check_auth', views.check_auth, name='check_auth'),


]
