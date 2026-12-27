"""
Entidade Review: depoimento de cliente exibido no carrossel e em /avaliacoes/.

Importante: cadastre apenas avaliações reais (ex.: copiadas do Google com
autorização). O seed cria exemplos marcados com `is_sample=True`, que aparecem
com o selo "exemplo" até serem substituídos.
"""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.core.models import TimeStampedModel


class Review(TimeStampedModel):
    class Source(models.TextChoices):
        GOOGLE = "google", "Google"
        INSTAGRAM = "instagram", "Instagram"
        SITE = "site", "Site"

    author_name = models.CharField("autor", max_length=120)
    rating = models.PositiveSmallIntegerField(
        "nota", default=5, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    text = models.TextField("depoimento")
    source = models.CharField("origem", max_length=20, choices=Source.choices, default=Source.GOOGLE)
    reviewed_at = models.DateField("data da avaliação", null=True, blank=True)
    is_published = models.BooleanField("publicada", default=True)
    is_sample = models.BooleanField("é exemplo", default=False, help_text="Marcado pelo seed; troque por avaliações reais.")

    class Meta:
        verbose_name = "avaliação"
        verbose_name_plural = "avaliações"
        ordering = ["-reviewed_at", "-created_at"]

    def __str__(self) -> str:
        return f"{self.author_name} ({self.rating}★)"

    @property
    def initials(self) -> str:
        """Iniciais para o avatar circular (ex.: 'Ana Lima' -> 'AL')."""
        parts = self.author_name.split()
        return "".join(p[0] for p in parts[:2]).upper()

    @property
    def stars(self) -> range:
        return range(self.rating)
