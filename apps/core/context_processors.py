"""
Context processor: disponibiliza em TODOS os templates os dados da empresa e o
link padrão do WhatsApp (usado no header, footer e botão flutuante).
"""
from apps.core.services import SiteSettingsService, WhatsAppService


def site_context(request):
    settings_service = SiteSettingsService()
    return {
        "site": settings_service.get_settings(),
        "whatsapp_link": WhatsAppService(settings_service).build_link(),
    }
