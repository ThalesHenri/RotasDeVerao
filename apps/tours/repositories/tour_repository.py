"""Consultas da entidade Tour. Todas partem apenas de passeios ativos."""
from typing import Optional

from django.db.models import Q, QuerySet

from apps.core.repositories import BaseRepository
from apps.tours.models import Category, Tour


class TourRepository(BaseRepository[Tour]):
    model = Tour

    def get_queryset(self) -> QuerySet:
        # Prefetch das relações usadas nos cards e na galeria do detalhe.
        return self.model.objects.filter(is_active=True).prefetch_related("categories", "photos")

    def get_by_slug(self, slug: str) -> Optional[Tour]:
        return self.get_queryset().filter(slug=slug).first()

    def list_featured(self) -> QuerySet:
        return self.get_queryset().filter(is_featured=True)

    def list_by_modality(self, modality: str) -> QuerySet:
        return self.get_queryset().filter(modality=modality)

    def list_by_category(self, category: Category) -> QuerySet:
        return self.get_queryset().filter(categories=category)

    def search(self, term: str) -> QuerySet:
        return self.get_queryset().filter(
            Q(name__icontains=term) | Q(city__icontains=term) | Q(short_description__icontains=term)
        ).distinct()

    def list_related(self, tour: Tour, limit: int = 3) -> QuerySet:
        """Passeios que compartilham ao menos uma categoria com o informado."""
        return (
            self.get_queryset()
            .filter(categories__in=tour.categories.all())
            .exclude(pk=tour.pk)
            .distinct()[:limit]
        )

    def list_cities(self) -> list[str]:
        return list(self.get_queryset().order_by("city").values_list("city", flat=True).distinct())
