"""Modelos abstratos reutilizados por todas as apps."""
from django.db import models


class TimeStampedModel(models.Model):
    """Adiciona datas de criação/atualização a qualquer entidade que herdar dela."""

    created_at = models.DateTimeField("criado em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        abstract = True
