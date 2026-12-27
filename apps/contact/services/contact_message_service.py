"""
Regras de negócio do contato: grava a mensagem e devolve o link do WhatsApp
já com o texto, para o cliente continuar a conversa na hora.
"""
from apps.contact.models import ContactMessage
from apps.contact.repositories import ContactMessageRepository
from apps.core.services import WhatsAppService


class ContactMessageService:
    def __init__(self, repository: ContactMessageRepository | None = None, whatsapp: WhatsAppService | None = None):
        self.repository = repository or ContactMessageRepository()
        self.whatsapp = whatsapp or WhatsAppService()

    def register(self, cleaned_data: dict) -> tuple[ContactMessage, str]:
        """Salva a mensagem e retorna (mensagem, link_whatsapp)."""
        message = self.repository.create(**cleaned_data)
        text = f"Olá! Sou {message.name}. {message.message}"
        return message, self.whatsapp.build_link(text)
