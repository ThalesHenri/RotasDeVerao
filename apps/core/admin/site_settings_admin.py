from django.contrib import admin

from apps.core.models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Admin do singleton: impede criar um segundo registro ou apagar o existente."""

    fieldsets = (
        ("Empresa", {"fields": ("company_name", "tagline", "cnpj", "cadastur")}),
        ("Contato", {"fields": ("whatsapp_number", "whatsapp_display", "whatsapp_default_message", "email", "instagram_handle")}),
        ("Localização", {"fields": ("address", "maps_embed_url", "maps_directions_url")}),
        ("Outros", {"fields": ("google_reviews_url", "payment_methods")}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
