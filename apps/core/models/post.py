from django.db import models
from django.urls import reverse

from .base import TimeStampedModel


class Post(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Rascunho"
        PUBLISHED = "published", "Publicado"

    title = models.CharField("título", max_length=180)
    slug = models.SlugField("endereço", unique=True, max_length=200)
    summary = models.CharField("resumo", max_length=280)
    body = models.TextField("conteúdo")
    image = models.ImageField("imagem de capa", upload_to="posts/", blank=True)
    status = models.CharField("situação", max_length=10, choices=Status.choices, default=Status.DRAFT)

    class Meta:
        verbose_name = "postagem"
        verbose_name_plural = "postagens"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:post_detail", kwargs={"slug": self.slug})