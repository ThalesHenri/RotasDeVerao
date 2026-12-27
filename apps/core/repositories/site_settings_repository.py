"""Acesso a dados da entidade SiteSettings (singleton)."""
from apps.core.models import SiteSettings

from .base_repository import BaseRepository


class SiteSettingsRepository(BaseRepository[SiteSettings]):
    model = SiteSettings

    def get_or_create_singleton(self) -> SiteSettings:
        """Retorna o registro único, criando-o com os valores padrão se não existir."""
        settings_obj, _ = self.model.objects.get_or_create(pk=1)
        return settings_obj
