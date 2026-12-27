"""
Entidade Combo: pacote de vários dias de passeio com preço fechado,
individual ou por casal (ex.: "Combo 4 dias").
"""
from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel


class Combo(TimeStampedModel):
    name = models.CharField("nome", max_length=120)
    slug = models.SlugField("slug", unique=True)
    days_count = models.PositiveSmallIntegerField("quantidade de dias")
    price_individual = models.DecimalField("preço individual", max_digits=8, decimal_places=2)
    price_couple = models.DecimalField("preço casal", max_digits=8, decimal_places=2, null=True, blank=True)
    price_old = models.DecimalField(
        "preço anterior (riscado)", max_digits=8, decimal_places=2, null=True, blank=True,
        help_text="Preencha para mostrar o 'de/por'.",
    )
    description = models.TextField("descrição", blank=True)
    cover_color = models.CharField("cor da capa", max_length=7, default="#a92052")
    is_active = models.BooleanField("ativo", default=True)
    order = models.PositiveSmallIntegerField("ordem", default=0)

    class Meta:
        verbose_name = "combo"
        verbose_name_plural = "combos"
        ordering = ["order", "-days_count"]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse("tours:combo_detail", kwargs={"slug": self.slug})

    @property
    def has_discount(self) -> bool:
        return bool(self.price_old and self.price_old > self.price_individual)
