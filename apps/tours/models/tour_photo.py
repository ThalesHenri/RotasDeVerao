from django.db import models

from apps.core.models import TimeStampedModel

from .tour import Tour


class TourPhoto(TimeStampedModel):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="photos", verbose_name="passeio")
    image = models.ImageField("foto", upload_to="tours/gallery/")
    caption = models.CharField("legenda", max_length=160, blank=True)
    order = models.PositiveSmallIntegerField("ordem", default=0)

    class Meta:
        verbose_name = "foto do passeio"
        verbose_name_plural = "fotos do passeio"
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.tour.name} - foto {self.order}"