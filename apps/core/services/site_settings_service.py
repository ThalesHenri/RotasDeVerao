"""Regras de negócio ligadas aos dados institucionais."""
from apps.core.models import SiteSettings
from apps.core.repositories import SiteSettingsRepository


class SiteSettingsService:
    def __init__(self, repository: SiteSettingsRepository | None = None):
        # Injeção de dependência simples: facilita testes com repositórios falsos.
        self.repository = repository or SiteSettingsRepository()

    def get_settings(self) -> SiteSettings:
        return self.repository.get_or_create_singleton()
