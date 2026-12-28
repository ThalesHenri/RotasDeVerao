from django import forms
from django.forms import inlineformset_factory

from apps.tours.models import Category, Tour, TourPhoto

from .slug_helpers import unique_slug


class TourManagementForm(forms.ModelForm):
    class Meta:
        model = Tour
        fields = (
            "name", "city", "categories", "modality", "duration", "tide_dependent", "return_time", "max_people",
            "short_description", "description", "highlights", "includes", "image",
            "price_cash", "price_installments", "installments", "price_note", "price_on_request",
            "is_featured", "is_active",
        )
        widgets = {
            "categories": forms.CheckboxSelectMultiple,
            "description": forms.Textarea(attrs={"rows": 5}),
            "highlights": forms.Textarea(attrs={"rows": 4, "placeholder": "Um destaque por linha"}),
            "includes": forms.Textarea(attrs={"rows": 4, "placeholder": "Um item por linha"}),
            "short_description": forms.TextInput(attrs={"placeholder": "Ex.: Passeio de dia inteiro pelo litoral sul"}),
            "price_note": forms.TextInput(attrs={"placeholder": "Ex.: valor por pessoa ou grupo"}),
        }
        help_texts = {
            "price_cash": "Valor em reais. Deixe em branco se o preço for sob consulta.",
            "price_installments": "Valor total parcelado, se houver.",
            "installments": "Quantidade máxima de parcelas.",
            "price_on_request": "Marque quando o cliente precisa pedir um orçamento.",
            "is_active": "Passeios inativos não aparecem no site.",
            "highlights": "Escreva um destaque em cada linha.",
            "includes": "Escreva um item incluso em cada linha.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            self.fields["is_active"].initial = True

    def save(self, commit=True):
        tour = super().save(commit=False)
        if not tour.slug:
            tour.slug = unique_slug(Tour, tour.name, tour.pk)
        if commit:
            tour.save()
            self.save_m2m()
        return tour


class TourPhotoManagementForm(forms.ModelForm):
    class Meta:
        model = TourPhoto
        fields = ("image", "caption", "order")


TourPhotoFormSet = inlineformset_factory(
    Tour,
    TourPhoto,
    form=TourPhotoManagementForm,
    extra=2,
    max_num=12,
    validate_max=True,
    can_delete=True,
)