from typing import Dict, Iterable

from django.contrib.auth.models import Group
from rest_framework.permissions import BasePermission, SAFE_METHODS


# Role names used as Groups
ROLE_ADMIN = "ADMIN"
ROLE_MANAGER = "MANAGER"
ROLE_STAFF = "STAFF"


def user_in_groups(user, groups: Iterable[str]) -> bool:
    if not user or not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    return user.groups.filter(name__in=list(groups)).exists()


class RolePermission(BasePermission):
    """
    Generic ACL permission by HTTP method.

    Views can define a `permission_groups` dict mapping methods to a set/list of
    role names (Group names) allowed. Example:

        permission_groups = {
            'GET': {ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF},
            'POST': {ROLE_ADMIN, ROLE_MANAGER},
            'PUT': {ROLE_ADMIN, ROLE_MANAGER},
            'PATCH': {ROLE_ADMIN, ROLE_MANAGER},
            'DELETE': {ROLE_ADMIN},
        }

    If not defined, defaults to read-only for authenticated users.
    """

    message = "Permissão negada para o seu perfil."

    def has_permission(self, request, view) -> bool:
        # Default: allow read-only to authenticated users
        if request.method in SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)

        mapping: Dict[str, Iterable[str]] = getattr(view, "permission_groups", {}) or {}

        allowed_groups = mapping.get(request.method)
        if not allowed_groups:
            # If method not mapped, deny by default for write ops
            return False

        return user_in_groups(request.user, allowed_groups)

