"""
Service "agregador" da página inicial.

A home mostra dados de várias apps (passeios, combos, avaliações). Em vez de a
view chamar cinco services, este service orquestra tudo e devolve um dicionário
pronto para o template.
"""
from apps.reviews.services import ReviewService
from apps.core.models import Partner, Post
from apps.tours.services import CategoryService, ComboService, TourService


class HomeService:
    # Opções do bloco "O que você quer viver?" -> slug da categoria de destino.
    INTERESTS = [
        ("Mergulhar em águas claras", "nautico", "🐠"),
        ("Viver uma aventura", "aventura", "🏍️"),
        ("Descobrir a cultura", "tradicional", "🏛️"),
        ("Ver o pôr do sol", "tradicional", "🌅"),
        ("Um dia só seu", "privativo", "🛥️"),
        ("Viajar com a família", "personalizado", "👨‍👩‍👧"),
    ]

    # Selos de confiança exibidos logo após os destaques.
    TRUST_BADGES = [
        ("Cadastur", "Agência registrada no Ministério do Turismo."),
        ("Guias e veículos credenciados", "Com busca no seu hotel."),
        ("Horários pela maré", "Os passeios respeitam a tábua da maré."),
        ("Atendimento humano", "Do planejamento até a volta."),
    ]

    def __init__(self):
        self.category_service = CategoryService()
        self.tour_service = TourService()
        self.combo_service = ComboService()
        self.review_service = ReviewService()

    def get_trust_badges(self, has_cadastur: bool) -> list:
        """Só exibe o selo Cadastur se a empresa realmente tiver o registro."""
        return [b for b in self.TRUST_BADGES if has_cadastur or b[0] != "Cadastur"]

    def get_context(self) -> dict:
        from apps.core.services import SiteSettingsService
        site = SiteSettingsService().get_settings()
        return {
            "categories": self.category_service.list_active(),
            "featured_tours": self.tour_service.list_featured(),
            "private_tours": self.tour_service.list_private()[:4],
            "seixas_tours": self.tour_service.search("Seixas")[:3],
            "combos": self.combo_service.list_active(),
            "reviews": self.review_service.list_published()[:9],
            "partners": Partner.objects.filter(is_active=True),
            "feed_posts": Post.objects.filter(status=Post.Status.PUBLISHED)[:4],
            "interests": self.INTERESTS,
            "trust_badges": self.get_trust_badges(site.cadastur),
        }
