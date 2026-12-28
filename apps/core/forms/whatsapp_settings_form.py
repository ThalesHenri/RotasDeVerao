from django import forms

from apps.core.models import SiteSettings


PAYMENT_METHOD_CHOICES = (
    ("Pix", "Pix"),
    ("Boleto", "Boleto"),
    ("Visa", "Visa"),
    ("Mastercard", "Mastercard"),
    ("American Express", "American Express"),
    ("Elo", "Elo"),
    ("Hipercard", "Hipercard"),
    ("Diners Club", "Diners Club"),
)


class WhatsAppSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = (
            "tagline",
            "banner_text",
            "about_title",
            "about_subtitle",
            "about_text",
            "whatsapp_number",
            "whatsapp_display",
            "whatsapp_default_message",
            "instagram_handle",
            "cadastur",
            "certifications",
            "payment_methods",
        )
        widgets = {
            "tagline": forms.TextInput(attrs={"placeholder": "Jampa te espera: bora conhecer?"}),
            "banner_text": forms.TextInput(attrs={"placeholder": "BORA PRA JAMPA?"}),
            "about_title": forms.TextInput(attrs={"placeholder": "Quem somos"}),
            "about_subtitle": forms.TextInput(attrs={"placeholder": "Gente da terra mostrando a Paraíba que a gente ama."}),
            "about_text": forms.Textarea(attrs={"rows": 8, "placeholder": "Conte a história da sua empresa."}),
            "whatsapp_number": forms.TextInput(attrs={"placeholder": "5583996465297"}),
            "whatsapp_display": forms.TextInput(attrs={"placeholder": "(83) 99646-5297"}),
            "whatsapp_default_message": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Olá! Vim pelo site e quero planejar minha viagem pela Paraíba.",
            }),
            "certifications": forms.Textarea(attrs={"rows": 4, "placeholder": "Cadastur\nABAV"}),
        }
        help_texts = {
            "whatsapp_number": "Use apenas números, incluindo o DDI 55 e o DDD. Ex.: 5583996465297.",
            "whatsapp_display": "Texto exibido no site para o visitante. Ex.: (83) 99646-5297.",
            "whatsapp_default_message": "Texto enviado automaticamente ao abrir o WhatsApp nos links do site.",
            "instagram_handle": "Informe o usuário sem @; ele será usado para montar o link do perfil.",
            "certifications": "Uma certificação por linha. O selo Cadastur também pode ser controlado acima.",
        }

    payment_methods = forms.MultipleChoiceField(
        label="Bandeiras e formas de pagamento aceitas",
        choices=PAYMENT_METHOD_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            self.initial["payment_methods"] = self.instance.payment_methods_list

    def clean_instagram_handle(self):
        return self.cleaned_data["instagram_handle"].strip().lstrip("@")

    def clean_payment_methods(self):
        return ", ".join(self.cleaned_data["payment_methods"])
