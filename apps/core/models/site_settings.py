"""
Entidade SiteSettings: dados institucionais editáveis pelo admin.

É um "singleton": existe apenas um registro (pk=1). Assim o cliente troca
WhatsApp, e-mail ou endereço sem precisar mexer em código.
"""
from django.db import models

from .base import TimeStampedModel


class SiteSettings(TimeStampedModel):
    company_name = models.CharField("nome da empresa", max_length=120, default="Rotas de Verão")
    tagline = models.CharField("slogan do topo", max_length=160, default="Jampa te espera: bora conhecer?")
    banner_text = models.CharField("frase do banner final", max_length=160, default="BORA PRA JAMPA?")
    about_title = models.CharField("título da página Quem Somos", max_length=160, default="Quem somos")
    about_subtitle = models.CharField("subtítulo da página Quem Somos", max_length=255, default="Gente da terra mostrando a Paraíba que a gente ama.")
    about_text = models.TextField(
        "texto da página Quem Somos",
        blank=True,
        default="A Rotas de Verão é uma agência de receptivo em João Pessoa. Organizamos passeios compartilhados, combos de vários dias e experiências privativas pelo litoral norte e sul da Paraíba.",
    )
    whatsapp_number = models.CharField(
        "WhatsApp (só dígitos, com DDI)",
        max_length=20,
        default="5583996465297",
        help_text="Ex.: 5583999999999 — usado para montar os links wa.me. PREENCHA com o número real.",
    )
    whatsapp_display = models.CharField("WhatsApp (exibição)", max_length=30, default="(83) 99646-5297")
    whatsapp_default_message = models.CharField(
        "mensagem padrão do WhatsApp",
        max_length=255,
        default="Olá! Vim pelo site e quero planejar minha viagem pela Paraíba.",
    )
    email = models.EmailField("e-mail", default="contato@rotasdeverao.com.br")
    instagram_handle = models.CharField("Instagram (sem @)", max_length=60, default="rotasdeverao")
    address = models.CharField(
        "endereço",
        max_length=255,
        default="Endereço a definir – João Pessoa – PB",
    )
    maps_embed_url = models.URLField(
        "URL do mapa (embed)",
        max_length=500,
        blank=True,
        default="https://www.google.com/maps?q=Jo%C3%A3o+Pessoa,+PB&output=embed",
    )
    maps_directions_url = models.URLField(
        "URL 'Como chegar'",
        max_length=500,
        blank=True,
        default="https://www.google.com/maps/dir/?api=1&destination=Jo%C3%A3o+Pessoa,+PB",
    )
    google_reviews_url = models.URLField("link das avaliações no Google", max_length=500, blank=True)
    cnpj = models.CharField("CNPJ", max_length=20, blank=True, default="")
    cadastur = models.BooleanField("possui Cadastur", default=False)
    certifications = models.TextField(
        "certificações adicionais",
        blank=True,
        help_text="Uma certificação por linha. Ex.: Cadastur, ABAV.",
    )
    payment_methods = models.CharField(
        "formas de pagamento (separadas por vírgula)",
        max_length=255,
        default="Pix, Boleto, Visa, Mastercard, American Express, Elo, Hipercard",
    )

    class Meta:
        verbose_name = "configuração do site"
        verbose_name_plural = "configurações do site"

    def __str__(self) -> str:
        return self.company_name

    def save(self, *args, **kwargs):
        # Força o singleton: qualquer gravação vira o registro de pk=1.
        self.pk = 1
        super().save(*args, **kwargs)

    @property
    def payment_methods_list(self) -> list[str]:
        """Formas de pagamento como lista, prontas para o template."""
        return [p.strip() for p in self.payment_methods.replace("\n", ",").split(",") if p.strip()]

    @property
    def certifications_list(self) -> list[str]:
        """Certificações configuradas, prontas para exibição."""
        return [item.strip() for item in self.certifications.splitlines() if item.strip()]
