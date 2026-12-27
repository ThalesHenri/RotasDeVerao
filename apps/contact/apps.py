from django.apps import AppConfig


class ContactConfig(AppConfig):
    """Captação de leads: formulário de contato e pedidos de roteiro personalizado."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.contact"
    verbose_name = "Contatos e roteiros"
