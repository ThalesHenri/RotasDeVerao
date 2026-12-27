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
        }
        context.update(
            tours=service.filter_catalog(**filters),
            filters=filters,
            cities=service.list_cities(),
            modalities=Tour.Modality.choices,
            categories=CategoryService().list_active(),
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
