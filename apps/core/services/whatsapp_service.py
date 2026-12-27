"""
Monta links do WhatsApp (wa.me) com mensagem pré-preenchida.

Centralizar isso evita espalhar a URL e o encoding de texto pelos templates.
"""
from urllib.parse import quote
from typing import Optional

from .site_settings_service import SiteSettingsService


class WhatsAppService:
    BASE_URL = "https://wa.me/{number}?text={text}"

    def __init__(self, settings_service: Optional[SiteSettingsService] = None):
        self.settings_service = settings_service or SiteSettingsService()

    def build_link(self, message: Optional[str] = None) -> str:
        """Link com a mensagem informada (ou a mensagem padrão do admin)."""
        cfg = self.settings_service.get_settings()
        text = message or cfg.whatsapp_default_message
        return self.BASE_URL.format(number=cfg.whatsapp_number, text=quote(text))

    def link_for_tour(self, tour_name: str) -> str:
        return self.build_link(f"Olá! Tenho interesse no passeio \"{tour_name}\". Pode me passar disponibilidade?")

    def link_for_combo(self, combo_name: str) -> str:
        return self.build_link(f"Olá! Quero saber mais sobre o {combo_name}.")
