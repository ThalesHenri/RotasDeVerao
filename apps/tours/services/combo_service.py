"""Regras de negócio de combos."""
from typing import Optional

from django.http import Http404

from apps.core.services import WhatsAppService
from apps.tours.models import Combo
from apps.tours.repositories import ComboRepository


class ComboService:
    def __init__(self, repository: Optional[ComboRepository] = None, whatsapp: Optional[WhatsAppService] = None):
        self.repository = repository or ComboRepository()
        self.whatsapp = whatsapp or WhatsAppService()

    def list_active(self):
        return self.repository.list_all()

    def get_by_slug_or_404(self, slug: str) -> Combo:
        combo = self.repository.get_by_slug(slug)
        if combo is None:
            raise Http404("Combo não encontrado.")
        return combo

    def get_detail_context(self, slug: str) -> dict:
        combo = self.get_by_slug_or_404(slug)
        return {
            "combo": combo,
            "booking_link": self.whatsapp.link_for_combo(combo.name),
            "other_combos": self.repository.list_all().exclude(pk=combo.pk),
        }
