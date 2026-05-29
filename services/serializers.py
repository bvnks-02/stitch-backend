from rest_framework import serializers
from .models import ServiceCategory, ServiceProvider, ServiceRequest

class ServiceProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceProvider
        fields = '__all__'

class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = '__all__'
        read_only_fields = ['id', 'habitant', 'property', 'created_at', 'updated_at']
