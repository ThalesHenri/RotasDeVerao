"""
Regras de negócio de passeios: filtros do catálogo, destaques, relacionados
e montagem do link de reserva pelo WhatsApp.
"""
from typing import Optional

from django.http import Http404

from apps.core.services import WhatsAppService
from apps.tours.models import Category, Tour
from apps.tours.repositories import TourRepository


class TourService:
    def __init__(self, repository: Optional[TourRepository] = None, whatsapp: Optional[WhatsAppService] = None):
        self.repository = repository or TourRepository()
        self.whatsapp = whatsapp or WhatsAppService()

    # ---- listagens --------------------------------------------------------
    def list_active(self):
        return self.repository.list_all()

    def list_featured(self):
        return self.repository.list_featured()

    def list_private(self):
        return self.repository.list_by_modality(Tour.Modality.PRIVATE)

    def list_by_category(self, category: Category):
        return self.repository.list_by_category(category)

    def search(self, term: str):
        return self.repository.search(term)

    def filter_catalog(self, *, query: str = "", city: str = "", modality: str = "", category: str = ""):
        """
        Aplica os filtros da página /passeios/. Cada filtro é opcional e
        valores inválidos de modalidade são ignorados (não quebram a página).
        """
        tours = self.repository.search(query) if query else self.repository.list_all()
        if city:
            tours = tours.filter(city__iexact=city)
        if modality in Tour.Modality.values:
            tours = tours.filter(modality=modality)
        if category:
            tours = tours.filter(categories__slug=category)
        return tours

    def list_cities(self) -> list[str]:
        return self.repository.list_cities()

    # ---- detalhe ----------------------------------------------------------
    def get_by_slug_or_404(self, slug: str) -> Tour:
        tour = self.repository.get_by_slug(slug)
        if tour is None:
            raise Http404("Passeio não encontrado.")
        return tour

    def get_detail_context(self, slug: str) -> dict:
        """Tudo o que a página de detalhe precisa, num único dicionário."""
        tour = self.get_by_slug_or_404(slug)
        return {
            "tour": tour,
            "related_tours": self.repository.list_related(tour),
            "booking_link": self.whatsapp.link_for_tour(tour.name),
        }
