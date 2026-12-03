from django.apps import AppConfig


class AccountsConfig(AppConfig):
    name = "accounts"

    def ready(self):
        # Register the signal that keeps role groups in sync.
        from . import signals  # noqa: F401
