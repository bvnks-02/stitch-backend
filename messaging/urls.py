from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ConversationViewSet, AnnouncementViewSet

router = DefaultRouter()
router.register(r'conversations', ConversationViewSet, basename='conversation')
router.register(r'announcements', AnnouncementViewSet, basename='announcement')

urlpatterns = [
    path('', include(router.urls)),
]
