from django import forms

from apps.core.models import SiteSettings


class WhatsAppSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ("whatsapp_number", "whatsapp_display", "whatsapp_default_message")
        widgets = {
            "whatsapp_number": forms.TextInput(attrs={"placeholder": "5583996465297"}),
            "whatsapp_display": forms.TextInput(attrs={"placeholder": "(83) 99646-5297"}),
            "whatsapp_default_message": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Olá! Vim pelo site e quero planejar minha viagem pela Paraíba.",
            }),
        }
        help_texts = {
            "whatsapp_number": "Use apenas números, incluindo o DDI 55 e o DDD. Ex.: 5583996465297.",
            "whatsapp_display": "Texto exibido no site para o visitante. Ex.: (83) 99646-5297.",
            "whatsapp_default_message": "Texto enviado automaticamente ao abrir o WhatsApp nos links do site.",
        }
