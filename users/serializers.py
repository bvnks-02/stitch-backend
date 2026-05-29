from rest_framework import serializers
from .models import CustomUser
from properties.serializers import PropertySerializer

class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'full_name', 'phone_number', 'role', 'property', 'apartment_number', 'building_block', 'floor_number', 'profile_photo', 'is_active', 'date_joined', 'created_by']
        read_only_fields = ['id', 'date_joined', 'created_by']
        extra_kwargs = {'password': {'write_only': True}}
    
    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = CustomUser(**validated_data)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save()
        return user
