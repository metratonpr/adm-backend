from django.apps import apps
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver

from core.permissions import ROLE_ADMIN, ROLE_MANAGER, ROLE_STAFF


@receiver(post_migrate)
def ensure_default_groups(sender, **kwargs):
    if sender.label != 'accounts':
        # Run once after accounts migration too, but allow any app to trigger
        pass

    # Create groups if missing
    admin_group, _ = Group.objects.get_or_create(name=ROLE_ADMIN)
    manager_group, _ = Group.objects.get_or_create(name=ROLE_MANAGER)
    staff_group, _ = Group.objects.get_or_create(name=ROLE_STAFF)

    # Assign broad permissions:
    # - ADMIN: all permissions
    # - MANAGER: add/change/view for all models
    # - STAFF: view-only for all models
    all_perms = Permission.objects.all()
    admin_group.permissions.set(all_perms)

    manager_perms = Permission.objects.filter(codename__regex=r'^(add|change|view)_')
    manager_group.permissions.set(manager_perms)

    staff_perms = Permission.objects.filter(codename__startswith='view_')
    staff_group.permissions.set(staff_perms)

