from rest_framework import serializers
from .models import FeeRequest, HabitantPayment

class HabitantPaymentSerializer(serializers.ModelSerializer):
    habitant_full_name = serializers.CharField(source='habitant.full_name', read_only=True)
    habitant_apartment_number = serializers.CharField(source='habitant.apartment_number', read_only=True)
    habitant_building_block = serializers.CharField(source='habitant.building_block', read_only=True)

    class Meta:
        model = HabitantPayment
        fields = [
            'id', 'fee_request', 'habitant', 'habitant_full_name', 'habitant_apartment_number',
            'habitant_building_block', 'status', 'amount', 'payment_date', 'confirmed_by', 
            'reminder_sent_at', 'notes'
        ]
        read_only_fields = fields

class FeeRequestSerializer(serializers.ModelSerializer):
    total_expected = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    total_collected = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    collection_rate = serializers.FloatField(read_only=True)
    paid_count = serializers.IntegerField(read_only=True)
    pending_count = serializers.IntegerField(read_only=True)
    overdue_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = FeeRequest
        fields = [
            'id', 'category', 'title', 'description', 'amount_per_habitant', 'target_habitants',
            'status', 'due_date', 'created_at', 'updated_at', 'total_expected', 'total_collected',
            'collection_rate', 'paid_count', 'pending_count', 'overdue_count'
        ]

    def create(self, validated_data):
        user = self.context['request'].user
        validated_data['created_by'] = user
        validated_data['property'] = user.property
        return super().create(validated_data)
