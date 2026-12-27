"""
Entidade TideEntry: um registro de maré (data, hora, altura).

Os dados devem vir da tábua oficial da Marinha (DHN) para o porto de
Cabedelo. Cadastre pelo admin; nada é inventado pelo seed.
"""
from django.db import models


class TideEntry(models.Model):
    class Kind(models.TextChoices):
        HIGH = "high", "Preia-mar (alta)"
        LOW = "low", "Baixa-mar (baixa)"

    date = models.DateField("data")
    time = models.TimeField("hora")
    height_m = models.DecimalField("altura (m)", max_digits=4, decimal_places=2)
    kind = models.CharField("tipo", max_length=4, choices=Kind.choices)
    location = models.CharField("porto de referência", max_length=80, default="Porto de Cabedelo (PB)")

    class Meta:
        verbose_name = "registro de maré"
        verbose_name_plural = "tábua da maré"
        ordering = ["date", "time"]
        constraints = [models.UniqueConstraint(fields=["date", "time", "location"], name="unique_tide_moment")]

    def __str__(self) -> str:
        return f"{self.date:%d/%m} {self.time:%H:%M} – {self.height_m} m"

    @property
    def is_good_for_pools(self) -> bool:
        """Maré baixa até 0,4 m costuma ser boa para piscinas naturais."""
        return self.kind == self.Kind.LOW and self.height_m <= 0.4
