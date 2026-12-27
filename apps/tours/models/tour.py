"""
Entidade Tour: um passeio/experiência vendido pela agência.

Preços: o site original mostra "a partir de R$ X à vista ou R$ Y em até N×".
Por isso há preço à vista, preço parcelado e número de parcelas. Passeios
"sob consulta" (ex.: lancha privativa) usam `price_on_request`.
"""
from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel

from .category import Category


class Tour(TimeStampedModel):
    class Modality(models.TextChoices):
        SHARED = "shared", "Compartilhado"
        PRIVATE = "private", "Privativo"

    # Identificação
    name = models.CharField("nome", max_length=150)
    slug = models.SlugField("slug", unique=True, max_length=160)
    categories = models.ManyToManyField(Category, verbose_name="categorias", related_name="tours", blank=True)
    city = models.CharField("cidade", max_length=80, help_text="Ex.: Conde, Cabedelo, João Pessoa")

    # Logística
    modality = models.CharField("modalidade", max_length=10, choices=Modality.choices, default=Modality.SHARED)
    duration = models.CharField("duração", max_length=60, blank=True, help_text="Ex.: Dia inteiro, 3 horas, ~7 horas")
    tide_dependent = models.BooleanField("depende da maré", default=False)
    return_time = models.CharField("retorno previsto", max_length=40, blank=True, help_text="Ex.: por volta das 17h30")
    max_people = models.PositiveSmallIntegerField("máx. de pessoas", null=True, blank=True)

    # Preço
    price_cash = models.DecimalField("preço à vista", max_digits=8, decimal_places=2, null=True, blank=True)
    price_installments = models.DecimalField("preço parcelado", max_digits=8, decimal_places=2, null=True, blank=True)
    installments = models.PositiveSmallIntegerField("parcelas", null=True, blank=True)
    price_note = models.CharField("observação de preço", max_length=160, blank=True, help_text="Ex.: até 3 pessoas · R$ 350 por casal")
    price_on_request = models.BooleanField("preço sob consulta", default=False)

    # Conteúdo
    short_description = models.CharField("resumo", max_length=255)
    description = models.TextField("descrição completa", blank=True)
    highlights = models.TextField("destaques (um por linha)", blank=True)
    includes = models.TextField("o que inclui (um por linha)", blank=True)
    image = models.ImageField("foto de capa", upload_to="tours/", blank=True)
    cover_color = models.CharField(
        "cor da capa (fallback)", max_length=7, default="#a8ae59",
        help_text="Usada no gradiente quando o passeio ainda não tem foto.",
    )

    # Vitrine
    is_featured = models.BooleanField("destaque na home", default=False)
    is_active = models.BooleanField("ativo", default=True)
    order = models.PositiveSmallIntegerField("ordem", default=0)

    class Meta:
        verbose_name = "passeio"
        verbose_name_plural = "passeios"
        ordering = ["order", "name"]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse("tours:tour_detail", kwargs={"slug": self.slug})

    # Helpers de apresentação (sem regra de negócio, só formatação de dados próprios)
    @property
    def is_private(self) -> bool:
        return self.modality == self.Modality.PRIVATE

    @property
    def highlights_list(self) -> list[str]:
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]

    @property
    def includes_list(self) -> list[str]:
        return [line.strip() for line in self.includes.splitlines() if line.strip()]
