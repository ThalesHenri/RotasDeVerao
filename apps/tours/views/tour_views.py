"""Views de passeios: catálogo com filtros, privativos e detalhe."""
from django.views.generic import TemplateView

from apps.tours.models import Tour
from apps.tours.services import CategoryService, TourService


class TourListView(TemplateView):
    """/passeios/ — lista com busca, filtro por cidade e modalidade (via GET)."""

    template_name = "tours/tour_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = TourService()
        filters = {
            "query": self.request.GET.get("q", "").strip(),
            "city": self.request.GET.get("cidade", "").strip(),
            "modality": self.request.GET.get("modalidade", "").strip(),
            "category": self.request.GET.get("categoria", "").strip(),
        }
        categories = CategoryService().list_active()
        selected_category = next((category for category in categories if category.slug == filters["category"]), None)
        tours = service.filter_catalog(
            query=filters["query"],
            city=filters["city"],
            modality=filters["modality"],
            category=filters["category"],
        )
        category_fallback = bool(filters["category"] and not tours.exists())
        if category_fallback:
            tours = service.filter_catalog(
                query=filters["query"],
                city=filters["city"],
                modality=filters["modality"],
            )
            selected_category = None
            filters["category"] = ""
        context.update(
            tours=tours,
            filters=filters,
            cities=service.list_cities(),
            modalities=Tour.Modality.choices,
            categories=categories,
            selected_category=selected_category,
            category_fallback=category_fallback,
        )
        return context


class PrivateExperiencesView(TemplateView):
    """/experiencias-privativas/ — 'Sua turma. Seu ritmo.'"""

    template_name = "tours/private_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tours"] = TourService().list_private()
        return context


class TourDetailView(TemplateView):
    template_name = "tours/tour_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(TourService().get_detail_context(kwargs["slug"]))
        return context
