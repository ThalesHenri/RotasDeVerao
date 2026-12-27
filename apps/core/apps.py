from django.apps import AppConfig


class CoreConfig(AppConfig):
    """App com o que é transversal ao site: dados da empresa, home e páginas institucionais."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
    verbose_name = "Configurações do site"
