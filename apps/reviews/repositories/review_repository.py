"""Consultas da entidade Review."""
from django.db.models import Avg, Count, QuerySet

from apps.core.repositories import BaseRepository
from apps.reviews.models import Review


class ReviewRepository(BaseRepository[Review]):
    model = Review

    def list_published(self) -> QuerySet:
        return self.model.objects.filter(is_published=True)

    def stats(self) -> dict:
        """Média e total das avaliações publicadas (agregado no banco)."""
        return self.list_published().aggregate(average=Avg("rating"), total=Count("id"))
