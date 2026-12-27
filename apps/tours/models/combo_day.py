"""Entidade ComboDay: o roteiro de um dia dentro de um combo."""
from django.db import models

from .combo import Combo
from .tour import Tour


class ComboDay(models.Model):
    combo = models.ForeignKey(Combo, verbose_name="combo", on_delete=models.CASCADE, related_name="days")
    day_number = models.PositiveSmallIntegerField("dia")
    title = models.CharField("roteiro do dia", max_length=200)
    tour = models.ForeignKey(
        Tour, verbose_name="passeio relacionado", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="combo_days",
        help_text="Opcional: liga o dia à página do passeio.",
    )

    class Meta:
        verbose_name = "dia do combo"
        verbose_name_plural = "dias do combo"
        ordering = ["day_number"]
        constraints = [
            models.UniqueConstraint(fields=["combo", "day_number"], name="unique_day_per_combo"),
        ]

    def __str__(self) -> str:
        return f"Dia {self.day_number}: {self.title}"
