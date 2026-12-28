from django.db import models

from .base import TimeStampedModel


class Partner(TimeStampedModel):
    name = models.CharField("nome do parceiro", max_length=120)
    logo = models.ImageField("logo", upload_to="partners/")
    website_url = models.URLField("site do parceiro", max_length=500, blank=True)
    is_active = models.BooleanField("exibir no site", default=True)
    order = models.PositiveSmallIntegerField("ordem", default=0)

    class Meta:
        verbose_name = "parceiro"
        verbose_name_plural = "parceiros"
        ordering = ["order", "name"]

    def __str__(self) -> str:
        return self.name