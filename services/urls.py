from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ServiceProviderViewSet, ServiceRequestViewSet

router = DefaultRouter()
router.register(r'service-providers', ServiceProviderViewSet, basename='service-provider')
router.register(r'service-requests', ServiceRequestViewSet, basename='service-request')

urlpatterns = [
    path('', include(router.urls)),
]
