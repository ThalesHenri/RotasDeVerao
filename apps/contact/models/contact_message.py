"""Entidade ContactMessage: mensagem enviada pelo formulário /contato/."""
from django.db import models

from apps.core.models import TimeStampedModel


class ContactMessage(TimeStampedModel):
    name = models.CharField("nome", max_length=120)
    email = models.EmailField("e-mail", blank=True)
    phone = models.CharField("WhatsApp/telefone", max_length=30)
    subject = models.CharField("assunto", max_length=150, blank=True)
    message = models.TextField("mensagem")
    is_answered = models.BooleanField("respondida", default=False)

    class Meta:
        verbose_name = "mensagem de contato"
        verbose_name_plural = "mensagens de contato"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} – {self.subject or 'sem assunto'}"
