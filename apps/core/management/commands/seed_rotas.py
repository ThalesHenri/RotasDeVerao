"""
Popula o banco com o catálogo do site (categorias, passeios e combos).

Uso:
    python manage.py seed_rotas          # cria/atualiza (idempotente)
    python manage.py seed_rotas --reset  # apaga o catálogo antes

Preços e roteiros são um ponto de partida (baseados no site de referência):
revise tudo pelo admin. As avaliações criadas são EXEMPLOS (is_sample=True) e
devem ser trocadas por depoimentos reais.
"""
from decimal import Decimal as D

from django.core.management.base import BaseCommand
from django.db import transaction

from apps.core.services import SiteSettingsService
from apps.reviews.models import Review
from apps.tours.models import Category, Combo, ComboDay, Tour

CATEGORIES = [
    # (slug, nome, descrição, ícone)
    ("tradicional", "Passeios tradicionais", "Os clássicos do litoral paraibano.", "🏖️"),
    ("nautico", "Passeios náuticos", "Piscinas naturais, ilhas e lancha.", "⛵"),
    ("aventura", "Experiências de aventura", "Buggy, quadriciclo e 4x4.", "🏍️"),
    ("privativo", "Experiências privativas", "Sua turma, seu ritmo.", "🚙"),
    ("interestadual", "Passeios interestaduais", "Destinos além da Paraíba.", "🗺️"),
    ("personalizado", "Roteiros personalizados", "Montamos a viagem do seu jeito.", "✍️"),
]

TOURS = [
    dict(
        slug="litoral-sul-e-seus-encontros", name="Litoral Sul e Seus Encontros", city="Conde",
        categories=["tradicional"], duration="Dia inteiro", modality="shared",
        price_cash=D("100"), price_installments=D("110"), installments=5,
        short_description="Gramame, Tambaba e Coqueirinho num só dia: falésias, rio e mar.",
        highlights="Encontro do rio Gramame com o mar\nPraia de Tambaba\nFalésias de Coqueirinho",
        includes="Transporte com busca no hotel\nGuia credenciado",
        is_featured=True, order=1, cover_color="#a8ae59",
    ),
    dict(
        slug="ilha-de-areia-vermelha", name="Ilha de Areia Vermelha", city="Cabedelo",
        categories=["nautico", "tradicional"], modality="shared", tide_dependent=True,
        return_time="por volta das 17h30",
        price_cash=D("90"), price_installments=D("100"), installments=5,
        short_description="O banco de areia que surge no meio do mar na maré baixa.",
        includes="Transporte com busca no hotel\nGuia credenciado", is_featured=True, order=2, cover_color="#a92052",
    ),
    dict(
        slug="buggy-praias-da-costa-do-conde", name="Buggy — Praias da Costa do Conde", city="Conde",
        categories=["aventura", "privativo"], duration="~7 horas", modality="private", max_people=3,
        price_cash=D("650"), price_installments=D("750"), installments=10,
        price_note="Até 3 pessoas. Grupo de 4? Consulte.",
        short_description="Buggy privativo pelas praias do Conde, no seu ritmo.",
        is_featured=True, order=3, cover_color="#efe570",
    ),
    dict(
        slug="lancha-privativa-litoral-norte", name="Lancha Privativa — Litoral Norte", city="Cabedelo",
        categories=["nautico", "privativo"], modality="private", tide_dependent=True,
        return_time="por volta das 17h30", price_on_request=True,
        short_description="Lancha exclusiva para o seu grupo no litoral norte.",
        is_featured=True, order=4, cover_color="#d48296",
    ),
    dict(
        slug="piscinas-naturais-do-seixas", name="Piscinas Naturais do Seixas", city="João Pessoa",
        categories=["nautico"], duration="3 horas", modality="shared", tide_dependent=True,
        price_cash=D("100"), price_installments=D("110"), installments=5,
        short_description="Águas claras no ponto mais oriental das Américas.",
        is_featured=True, order=5, cover_color="#a92052",
    ),
    dict(
        slug="piscinas-naturais-de-picaozinho", name="Piscinas Naturais de Picãozinho", city="João Pessoa",
        categories=["nautico"], modality="shared", tide_dependent=True, return_time="por volta das 17h30",
        price_cash=D("100"), price_installments=D("110"), installments=5,
        short_description="Recifes de corais e peixinhos a poucos minutos da orla de Tambaú.",
        is_featured=True, order=6, cover_color="#d48296",
    ),
    dict(
        slug="combo-litoral-norte-ilha-de-areia-vermelha", name="Combo Litoral Norte + Ilha de Areia Vermelha",
        city="Cabedelo", categories=["tradicional", "nautico"], duration="Dia inteiro", modality="shared",
        price_cash=D("160"), price_installments=D("180"), installments=5,
        short_description="História em Cabedelo, Areia Vermelha e pôr do sol no Jacaré.",
        highlights="Fortaleza de Santa Catarina\nIlha de Areia Vermelha\nPôr do sol no Parque do Jacaré",
        is_featured=True, order=7, cover_color="#a8ae59",
    ),
    dict(
        slug="litoral-sul-e-seus-encontros-quadriciclo", name="Litoral Sul e Seus Encontros + Quadriciclo",
        city="Conde", categories=["aventura", "tradicional"], duration="Dia inteiro", modality="shared",
        price_cash=D("260"), price_note="R$ 260 individual · R$ 350 por casal",
        short_description="O Litoral Sul completo com 1h40 de trilha de quadriciclo.",
        is_featured=True, order=8, cover_color="#efe570",
    ),
    dict(
        slug="jeep-privativo-litoral-sul-ou-norte", name="Jeep Privativo — Litoral Sul ou Norte",
        city="João Pessoa", categories=["privativo", "aventura"], duration="~7 horas", modality="private",
        max_people=4, price_cash=D("850"), price_note="Até 4 pessoas",
        short_description="Jeep exclusivo para você escolher o litoral e o ritmo.",
        order=9, cover_color="#a92052",
    ),
    dict(
        slug="passeio-4x4-privativo-litoral-sul", name="Passeio 4x4 Privativo — Litoral Sul",
        city="Conde", categories=["privativo", "aventura"], modality="private", price_on_request=True,
        short_description="Trilhas e praias do Litoral Sul num 4x4 só do seu grupo.",
        order=10, cover_color="#a8ae59",
    ),
]

COMBOS = [
    dict(
        slug="combo-4-dias", name="Combo 4 dias", days_count=4,
        price_individual=D("589.99"), price_couple=D("989.99"), order=1, cover_color="#d48296",
        days=[
            ("Litoral Sul + Quadriciclo", "litoral-sul-e-seus-encontros-quadriciclo"),
            ("Litoral Sul Belíssimo", None),
            ("Litoral Norte + Ilha de Areia Vermelha + Parque do Jacaré", "combo-litoral-norte-ilha-de-areia-vermelha"),
            ("Piscinas naturais do Seixas", "piscinas-naturais-do-seixas"),
        ],
    ),
    dict(
        slug="combo-3-dias", name="Combo 3 dias", days_count=3,
        price_individual=D("489.99"), price_couple=D("799.99"), order=2, cover_color="#a8ae59",
        days=[
            ("Litoral Sul e Seus Encontros + Quadriciclo", "litoral-sul-e-seus-encontros-quadriciclo"),
            ("Litoral Norte", "combo-litoral-norte-ilha-de-areia-vermelha"),
            ("Piscinas naturais do Seixas", "piscinas-naturais-do-seixas"),
        ],
    ),
    dict(
        slug="combo-2-dias", name="Combo 2 dias", days_count=2,
        price_individual=D("399.99"), price_couple=D("599.99"), price_old=D("450"), order=3, cover_color="#a92052",
        days=[
            ("Litoral Sul e Seus Encontros + Quadriciclo", "litoral-sul-e-seus-encontros-quadriciclo"),
            ("Litoral Norte", "combo-litoral-norte-ilha-de-areia-vermelha"),
        ],
    ),
    dict(
        slug="combo-quadriciclo-1-dia", name="Combo Quadriciclo — 1 dia", days_count=1,
        price_individual=D("260"), price_couple=D("350"), order=4, cover_color="#efe570",
        days=[("Litoral Sul e Seus Encontros + Quadriciclo", "litoral-sul-e-seus-encontros-quadriciclo")],
    ),
]

# Depoimentos ilustrativos (fictícios) só para o layout não ficar vazio.
SAMPLE_REVIEWS = [
    ("Cliente Exemplo A", "Texto de exemplo: troque por uma avaliação real no admin."),
    ("Cliente Exemplo B", "Texto de exemplo: guia atencioso, passeio pontual e bem organizado."),
    ("Cliente Exemplo C", "Texto de exemplo: o pôr do sol no Jacaré foi o ponto alto da viagem."),
]


class Command(BaseCommand):
    help = "Cria categorias, passeios, combos e avaliações de exemplo."

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Apaga o catálogo antes de popular.")

    @transaction.atomic
    def handle(self, *args, **options):
        if options["reset"]:
            ComboDay.objects.all().delete()
            Combo.objects.all().delete()
            Tour.objects.all().delete()
            Category.objects.all().delete()
            Review.objects.filter(is_sample=True).delete()

        SiteSettingsService().get_settings()  # garante o singleton com valores padrão

        categories = {}
        for order, (slug, name, desc, icon) in enumerate(CATEGORIES, start=1):
            categories[slug], _ = Category.objects.update_or_create(
                slug=slug, defaults=dict(name=name, short_description=desc, icon=icon, order=order)
            )

        for data in TOURS:
            data = dict(data)
            cats = data.pop("categories")
            tour, _ = Tour.objects.update_or_create(slug=data.pop("slug"), defaults=data)
            tour.categories.set([categories[c] for c in cats])

        for data in COMBOS:
            data = dict(data)
            days = data.pop("days")
            combo, _ = Combo.objects.update_or_create(slug=data.pop("slug"), defaults=data)
            combo.days.all().delete()
            for number, (title, tour_slug) in enumerate(days, start=1):
                ComboDay.objects.create(
                    combo=combo, day_number=number, title=title,
                    tour=Tour.objects.filter(slug=tour_slug).first() if tour_slug else None,
                )

        if not Review.objects.exists():
            for author, text in SAMPLE_REVIEWS:
                Review.objects.create(author_name=author, text=text, rating=5, is_sample=True)

        self.stdout.write(self.style.SUCCESS(
            f"Seed ok: {Category.objects.count()} categorias, {Tour.objects.count()} passeios, "
            f"{Combo.objects.count()} combos, {Review.objects.count()} avaliações."
        ))
