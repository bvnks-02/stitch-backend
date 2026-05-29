from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Property
from .serializers import PropertySerializer
from .permissions import IsSuperuserOrReadOnly
from users.models import CustomUser
from users.serializers import CustomUserSerializer
from fees.models import FeeRequest, HabitantPayment

class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [IsSuperuserOrReadOnly]

    @action(detail=True, methods=['get'])
    def habitants(self, request, pk=None):
        property_obj = self.get_object()
        habitants = CustomUser.objects.filter(property=property_obj, role='habitant')
        serializer = CustomUserSerializer(habitants, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        property_obj = self.get_object()
        total_users = CustomUser.objects.filter(property=property_obj).count()
        active_fees_count = FeeRequest.objects.filter(property=property_obj, status='active').count()
        pending_payments_count = HabitantPayment.objects.filter(fee_request__property=property_obj, status='pending').count()
        
        return Response({
            'total_users': total_users,
            'active_fees_count': active_fees_count,
            'pending_payments_count': pending_payments_count,
        })
