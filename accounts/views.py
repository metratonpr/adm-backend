from django.contrib.auth import get_user_model
from rest_framework import viewsets, mixins, permissions, decorators, response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView

from core.permissions import RolePermission, ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF
from .serializers import UserSerializer, MeSerializer, CreateUserSerializer


User = get_user_model()


class UsersViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer
    permission_classes = [RolePermission]

    permission_groups = {
        'GET': {ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF},
        'POST': {ROLE_ADMIN, ROLE_MANAGER},
        'PUT': {ROLE_ADMIN, ROLE_MANAGER},
        'PATCH': {ROLE_ADMIN, ROLE_MANAGER},
        'DELETE': {ROLE_ADMIN},
    }

    def get_serializer_class(self):
        if self.action == 'create':
            return CreateUserSerializer
        return super().get_serializer_class()


class MeViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = MeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request, *args, **kwargs):
        ser = self.get_serializer(request.user)
        return response.Response(ser.data)


# JWT views are imported from SimpleJWT in urls

