"""
Entidade ItineraryRequest: pedido de roteiro personalizado
(/passeios/roteiro-personalizado/). Guarda o que o cliente quer para a
equipe montar a proposta.
"""
from typing import Optional

from django.db import models

from apps.core.models import TimeStampedModel


class ItineraryRequest(TimeStampedModel):
    class Status(models.TextChoices):
        NEW = "new", "Novo"
        IN_PROGRESS = "in_progress", "Em montagem"
        SENT = "sent", "Proposta enviada"
        CLOSED = "closed", "Fechado"

    name = models.CharField("nome", max_length=120)
    phone = models.CharField("WhatsApp", max_length=30)
    email = models.EmailField("e-mail", blank=True)
    arrival_date = models.DateField("chegada", null=True, blank=True)
    departure_date = models.DateField("partida", null=True, blank=True)
    adults = models.PositiveSmallIntegerField("adultos", default=2)
    children = models.PositiveSmallIntegerField("crianças", default=0)
    interests = models.CharField("interesses", max_length=255, blank=True)
    hotel = models.CharField("hospedagem", max_length=150, blank=True)
    notes = models.TextField("observações", blank=True)
    status = models.CharField("status", max_length=20, choices=Status.choices, default=Status.NEW)

    class Meta:
        verbose_name = "pedido de roteiro"
        verbose_name_plural = "pedidos de roteiro"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} ({self.get_status_display()})"

    @property
    def nights(self) -> Optional[int]:
        if self.arrival_date and self.departure_date:
            return (self.departure_date - self.arrival_date).days
        return None
