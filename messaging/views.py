from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Conversation, Message, Announcement, AnnouncementReaction
from .serializers import ConversationSerializer, MessageSerializer, AnnouncementSerializer, AnnouncementReactionSerializer

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.role in ['admin_volunteer', 'admin_salaried', 'superuser']

class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.conversations.all()

    def perform_create(self, serializer):
        serializer.save(property=self.request.user.property)

    @action(detail=True, methods=['get', 'post'])
    def messages(self, request, pk=None):
        conversation = self.get_object()
        if request.method == 'GET':
            messages = conversation.messages.all().order_by('sent_at')
            serializer = MessageSerializer(messages, many=True)
            return Response(serializer.data)
        elif request.method == 'POST':
            serializer = MessageSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(conversation=conversation, sender=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'], url_path='mark-read')
    def mark_read(self, request, pk=None):
        conversation = self.get_object()
        conversation.messages.exclude(sender=request.user).update(is_read=True)
        return Response({'status': 'messages marked as read'})

class AnnouncementViewSet(viewsets.ModelViewSet):
    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrReadOnly]

    def get_queryset(self):
        if not self.request.user.property:
            return Announcement.objects.none()
        return Announcement.objects.filter(property=self.request.user.property)

    def perform_create(self, serializer):
        serializer.save(property=self.request.user.property, author=self.request.user)

    @action(detail=True, methods=['post'])
    def react(self, request, pk=None):
        announcement = self.get_object()
        reaction = request.data.get('reaction')
        if reaction not in dict(AnnouncementReaction.REACTION_CHOICES):
            return Response({'error': 'Invalid reaction'}, status=status.HTTP_400_BAD_REQUEST)
        
        reaction_obj, created = AnnouncementReaction.objects.update_or_create(
            announcement=announcement, habitant=request.user,
            defaults={'reaction': reaction}
        )
        serializer = AnnouncementReactionSerializer(reaction_obj)
        return Response(serializer.data)
