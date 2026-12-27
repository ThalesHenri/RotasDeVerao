from django import forms

from apps.contact.models import ItineraryRequest


class ItineraryRequestForm(forms.ModelForm):
    # Campo de múltipla escolha "amigável"; vira texto em `interests` no clean.
    INTEREST_CHOICES = [
        ("praias", "Praias e piscinas naturais"),
        ("aventura", "Aventura (buggy, quadriciclo, 4x4)"),
        ("cultura", "Cultura e história"),
        ("por-do-sol", "Pôr do sol"),
        ("familia", "Programa em família"),
        ("privativo", "Experiência privativa"),
    ]
    interest_options = forms.MultipleChoiceField(
        label="O que vocês querem viver?", choices=INTEREST_CHOICES,
        widget=forms.CheckboxSelectMultiple, required=False,
    )

    class Meta:
        model = ItineraryRequest
        fields = ["name", "phone", "email", "arrival_date", "departure_date", "adults", "children", "hotel", "notes"]
        widgets = {
            "arrival_date": forms.DateInput(attrs={"type": "date"}),
            "departure_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Algo que devemos saber?"}),
        }

    def clean(self):
        cleaned = super().clean()
        arrival, departure = cleaned.get("arrival_date"), cleaned.get("departure_date")
        if arrival and departure and departure < arrival:
            self.add_error("departure_date", "A partida precisa ser depois da chegada.")
        # Converte os checkboxes em texto legível para o campo do modelo.
        labels = dict(self.INTEREST_CHOICES)
        cleaned["interests"] = ", ".join(labels[k] for k in cleaned.get("interest_options", []))
        return cleaned

    def to_model_data(self) -> dict:
        """Dados prontos para o service (só campos do modelo)."""
        data = {f: self.cleaned_data.get(f) for f in self.Meta.fields}
        data["interests"] = self.cleaned_data.get("interests", "")
        return data
