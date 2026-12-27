"""Consultas da entidade Combo (já trazendo os dias do roteiro)."""
from typing import Optional

from django.db.models import QuerySet

from apps.core.repositories import BaseRepository
from apps.tours.models import Combo


class ComboRepository(BaseRepository[Combo]):
    model = Combo

    def get_queryset(self) -> QuerySet:
        return self.model.objects.filter(is_active=True).prefetch_related("days__tour")

    def get_by_slug(self, slug: str) -> Optional[Combo]:
        return self.get_queryset().filter(slug=slug).first()
