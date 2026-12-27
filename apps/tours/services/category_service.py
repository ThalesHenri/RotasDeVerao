"""Regras de negócio de categorias."""
from typing import Optional

from django.http import Http404

from apps.tours.models import Category
from apps.tours.repositories import CategoryRepository


class CategoryService:
    def __init__(self, repository: Optional[CategoryRepository] = None):
        self.repository = repository or CategoryRepository()

    def list_active(self):
        return self.repository.list_active()

    def get_by_slug_or_404(self, slug: str) -> Category:
        category = self.repository.get_active_by_slug(slug)
        if category is None:
            raise Http404("Categoria não encontrada.")
        return category
