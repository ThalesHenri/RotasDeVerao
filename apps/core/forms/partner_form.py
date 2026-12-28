from django import forms

from apps.core.models import Partner


class PartnerManagementForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = ("name", "logo", "website_url", "is_active", "order")
        help_texts = {
            "logo": "Use um logotipo legível em fundo transparente, se disponível.",
            "is_active": "Parceiros inativos ficam ocultos no site.",
        }