from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self) -> None:
        # Ensure default groups (roles) exist
        try:
            from . import signals  # noqa: F401
        except Exception:
            # Avoid raising at import time during migrations collection
            pass
        return
