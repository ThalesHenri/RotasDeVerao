"""Entidade Category: agrupa passeios (tradicional, náutico, aventura...)."""
from urllib.parse import urlencode

from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel


class Category(TimeStampedModel):
    name = models.CharField("nome", max_length=80)
    slug = models.SlugField("slug", unique=True, help_text="Usado na URL: /categorias/<slug>/")
    short_description = models.CharField("descrição curta", max_length=200, blank=True)
    icon = models.CharField("ícone (emoji)", max_length=8, blank=True)
    order = models.PositiveSmallIntegerField("ordem", default=0)
    is_active = models.BooleanField("ativa", default=True)

    class Meta:
        verbose_name = "categoria"
        verbose_name_plural = "categorias"
        ordering = ["order", "name"]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return f"{reverse('tours:tour_list')}?{urlencode({'categoria': self.slug})}"
