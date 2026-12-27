"""Regras de negócio do roteiro personalizado."""
from typing import Optional

from apps.contact.models import ItineraryRequest
from apps.contact.repositories import ItineraryRequestRepository
from apps.core.services import WhatsAppService


class ItineraryRequestService:
    # Os três passos exibidos na página ("Como funciona").
    STEPS = [
        ("Conte seu plano", "Datas, quantas pessoas e o que vocês gostam de fazer."),
        ("Escolhemos juntos", "Montamos a proposta e ajustamos até ficar do seu jeito."),
        ("Receba tudo organizado", "Horários, pontos de encontro e transfers confirmados."),
    ]

    def __init__(self, repository: Optional[ItineraryRequestRepository] = None, whatsapp: Optional[WhatsAppService] = None):
        self.repository = repository or ItineraryRequestRepository()
        self.whatsapp = whatsapp or WhatsAppService()

    def register(self, cleaned_data: dict) -> tuple[ItineraryRequest, str]:
        request_obj = self.repository.create(**cleaned_data)
        return request_obj, self.whatsapp.build_link(self._summary(request_obj))

    @staticmethod
    def _summary(req: ItineraryRequest) -> str:
        """Resumo do pedido em texto corrido para a mensagem de WhatsApp."""
        parts = [f"Olá! Sou {req.name} e quero um roteiro personalizado."]
        if req.arrival_date and req.departure_date:
            parts.append(f"Datas: {req.arrival_date:%d/%m} a {req.departure_date:%d/%m}.")
        parts.append(f"Somos {req.adults} adulto(s) e {req.children} criança(s).")
        if req.interests:
            parts.append(f"Interesses: {req.interests}.")
        return " ".join(parts)
