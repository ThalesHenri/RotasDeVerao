from django.db import models


class TideSyncState(models.Model):
    status = models.CharField(max_length=10, default="loading")
    processed = models.PositiveSmallIntegerField(default=0)
    total = models.PositiveSmallIntegerField(default=14)
    percent = models.PositiveSmallIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "estado da sincronização da maré"
        verbose_name_plural = "estado da sincronização da maré"

    def __str__(self):
        return self.status
