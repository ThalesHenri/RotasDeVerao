from django import forms
from django.forms import inlineformset_factory

from apps.tours.models import Combo, ComboDay

from .slug_helpers import unique_slug


class ComboManagementForm(forms.ModelForm):
    class Meta:
        model = Combo
        fields = ("name", "days_count", "price_individual", "price_couple", "price_old", "description", "is_active")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
        help_texts = {
            "price_individual": "Preço total do pacote para uma pessoa.",
            "price_couple": "Opcional. Preencha se houver um valor especial para casal.",
            "price_old": "Opcional. Preencha para mostrar o preço antigo riscado.",
            "is_active": "Pacotes inativos não aparecem no site.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            self.fields["is_active"].initial = True

    def save(self, commit=True):
        combo = super().save(commit=False)
        if not combo.slug:
            combo.slug = unique_slug(Combo, combo.name, combo.pk)
        if commit:
            combo.save()
        return combo


class ComboDayManagementForm(forms.ModelForm):
    class Meta:
        model = ComboDay
        fields = ("day_number", "title", "tour")
        labels = {"day_number": "Dia", "title": "O que será feito nesse dia", "tour": "Passeio relacionado (opcional)"}


ComboDayFormSet = inlineformset_factory(
    Combo,
    ComboDay,
    form=ComboDayManagementForm,
    extra=1,
    can_delete=True,
    min_num=0,
    validate_min=False,
)