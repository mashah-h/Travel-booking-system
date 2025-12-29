from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PackageViewSet
from .views_api import admin_dashboard_data



router = DefaultRouter()    
router.register(r'packages', PackageViewSet, basename='package')

urlpatterns = [
    path('', include(router.urls)),
    path('admin/dashboard/', admin_dashboard_data, name='admin_dashboard_data'),

]

