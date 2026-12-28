from django import forms

from apps.reviews.models import Review


class ReviewManagementForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("author_name", "rating", "text", "source", "reviewed_at", "is_published", "is_sample")
        widgets = {
            "rating": forms.NumberInput(attrs={"min": 1, "max": 5}),
            "text": forms.Textarea(attrs={"rows": 6}),
            "reviewed_at": forms.DateInput(attrs={"type": "date"}),
        }
        help_texts = {
            "is_published": "Avaliações não publicadas ficam ocultas no site.",
            "is_sample": "Marque quando o texto for apenas um exemplo, não uma avaliação real.",
        }