from rest_framework import viewsets

from core.permissions import RolePermission, ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF
from .models import Configuracao
from .serializers import ConfiguracaoSerializer


class ConfiguracaoViewSet(viewsets.ModelViewSet):
    queryset = Configuracao.objects.all()
    serializer_class = ConfiguracaoSerializer
    permission_classes = [RolePermission]
    permission_groups = {
        'GET': {ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF},
        'POST': {ROLE_ADMIN, ROLE_MANAGER},
        'PUT': {ROLE_ADMIN, ROLE_MANAGER},
        'PATCH': {ROLE_ADMIN, ROLE_MANAGER},
        'DELETE': {ROLE_ADMIN},
    }

