from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import ServiceProvider, ServiceRequest
from .serializers import ServiceProviderSerializer, ServiceRequestSerializer

class IsAdminOrSuperuserOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.role in ['admin_volunteer', 'admin_salaried', 'superuser']

class ServiceProviderViewSet(viewsets.ModelViewSet):
    queryset = ServiceProvider.objects.all()
    serializer_class = ServiceProviderSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSuperuserOrReadOnly]

class ServiceRequestViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['admin_volunteer', 'admin_salaried', 'superuser']:
            return ServiceRequest.objects.filter(property=user.property)
        return ServiceRequest.objects.filter(habitant=user)

    def perform_create(self, serializer):
        serializer.save(habitant=self.request.user, property=self.request.user.property)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        user = request.user
        is_admin = user.role in ['admin_volunteer', 'admin_salaried', 'superuser']
        
        if not is_admin:
            if instance.status == 'completed':
                return Response({'error': 'Cannot update a completed request.'}, status=status.HTTP_400_BAD_REQUEST)
            
            # Restrict habitant from changing status or assignment
            mutable_data = request.data.copy()
            if 'status' in mutable_data:
                del mutable_data['status']
            if 'assigned_provider' in mutable_data:
                del mutable_data['assigned_provider']
                
            serializer = self.get_serializer(instance, data=mutable_data, partial=partial)
        else:
            serializer = self.get_serializer(instance, data=request.data, partial=partial)

        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response(serializer.data)
