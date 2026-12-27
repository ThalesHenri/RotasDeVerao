"""Regras de negócio das avaliações."""
from typing import Optional

from apps.reviews.repositories import ReviewRepository


class ReviewService:
    def __init__(self, repository: Optional[ReviewRepository] = None):
        self.repository = repository or ReviewRepository()

    def list_published(self):
        return self.repository.list_published()

    def get_summary(self) -> dict:
        """Resumo para o cabeçalho de /avaliacoes/: média arredondada e total."""
        stats = self.repository.stats()
        average = stats["average"] or 0
        return {"average": round(average, 1), "total": stats["total"]}
