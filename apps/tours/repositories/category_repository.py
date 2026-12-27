"""Consultas da entidade Category."""
from typing import Optional

from django.db.models import Count, Q, QuerySet

from apps.core.repositories import BaseRepository
from apps.tours.models import Category


class CategoryRepository(BaseRepository[Category]):
    model = Category

    def list_active(self) -> QuerySet:
        # Anota a quantidade de passeios ativos para exibir "N passeios" nos cards.
        return self.model.objects.filter(is_active=True).annotate(
            active_tours=Count("tours", filter=Q(tours__is_active=True))
        )

    def get_active_by_slug(self, slug: str) -> Optional[Category]:
        return self.list_active().filter(slug=slug).first()
