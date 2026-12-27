from django.apps import AppConfig


class ToursConfig(AppConfig):
    """Catálogo: categorias, passeios e combos."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tours"
    verbose_name = "Passeios"
