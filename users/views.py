from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import CustomUser
from .serializers import CustomUserSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.conf import settings
from rest_framework.views import APIView
from .permissions import IsSuperuser

class LogoutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                if 'rest_framework_simplejwt.token_blacklist' in settings.INSTALLED_APPS:
                    token.blacklist()
            return Response(status=status.HTTP_200_OK)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class UserViewSet(viewsets.ModelViewSet):
    serializer_class = CustomUserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsSuperuser()]
        return super().get_permissions()

    def get_queryset(self):
        user = self.request.user
        if user.role == 'superuser':
            return CustomUser.objects.all()
        elif user.role in ['admin_volunteer', 'admin_salaried']:
            return CustomUser.objects.filter(property=user.property)
        elif user.role == 'habitant':
            return CustomUser.objects.filter(property=user.property)
        return CustomUser.objects.none()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=False, methods=['get'])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
