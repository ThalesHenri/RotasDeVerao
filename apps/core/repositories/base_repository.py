"""
Repositório base.

A camada de repositório é a ÚNICA que conversa com o ORM. Services e views
nunca chamam `Model.objects` diretamente: assim, trocar uma consulta, adicionar
cache ou mudar o banco afeta só este nível.
"""
from typing import Generic, Optional, TypeVar

from django.db import models

ModelT = TypeVar("ModelT", bound=models.Model)


class BaseRepository(Generic[ModelT]):
    """Operações CRUD genéricas. Repositórios concretos definem `model`."""

    model: type[ModelT]

    def get_queryset(self) -> models.QuerySet:
        """Ponto único para o queryset base (subclasses podem filtrar ativos, etc.)."""
        return self.model.objects.all()

    def get_by_id(self, pk) -> Optional[ModelT]:
        return self.get_queryset().filter(pk=pk).first()

    def list_all(self) -> models.QuerySet:
        return self.get_queryset()

    def create(self, **data) -> ModelT:
        return self.model.objects.create(**data)

    def update(self, instance: ModelT, **data) -> ModelT:
        for field, value in data.items():
            setattr(instance, field, value)
        instance.save()
        return instance

    def delete(self, instance: ModelT) -> None:
        instance.delete()
