from rest_framework import serializers
from .models import Conversation, Message, Announcement, AnnouncementReaction

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'conversation', 'sender', 'content', 'is_read', 'sent_at']
        read_only_fields = ['id', 'sender', 'is_read', 'sent_at', 'conversation']

class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    class Meta:
        model = Conversation
        fields = ['id', 'participants', 'property', 'created_at', 'messages']
        read_only_fields = ['id', 'property', 'created_at']

    def validate_participants(self, participants):
        request = self.context.get('request')
        if not request or not request.user.property:
            raise serializers.ValidationError("User has no associated property.")
        
        user_property = request.user.property
        for participant in participants:
            if participant.property != user_property:
                raise serializers.ValidationError(f"User {participant.email} is not in the same property.")
        return participants

class AnnouncementReactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnnouncementReaction
        fields = ['id', 'announcement', 'habitant', 'reaction']
        read_only_fields = ['id', 'announcement', 'habitant']

class AnnouncementSerializer(serializers.ModelSerializer):
    reactions = AnnouncementReactionSerializer(many=True, read_only=True)
    class Meta:
        model = Announcement
        fields = ['id', 'property', 'author', 'title', 'content', 'is_pinned', 'created_at', 'reactions']
        read_only_fields = ['id', 'property', 'author', 'created_at']

    def validate(self, attrs):
        is_pinned = attrs.get('is_pinned', self.instance.is_pinned if self.instance else False)
        if is_pinned:
            request = self.context.get('request')
            property_id = self.instance.property.id if self.instance else (request.user.property.id if request.user.property else None)
            if not property_id:
                raise serializers.ValidationError("Property is required to check pinned announcements.")
                
            pinned_count = Announcement.objects.filter(property_id=property_id, is_pinned=True)
            if self.instance:
                pinned_count = pinned_count.exclude(id=self.instance.id)
            if pinned_count.count() >= 3:
                raise serializers.ValidationError({"is_pinned": "Cannot have more than 3 pinned announcements per property."})
        return attrs
