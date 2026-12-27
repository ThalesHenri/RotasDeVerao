"""Views de categorias: /categorias/<slug>/."""
from django.views.generic import TemplateView

from apps.tours.services import CategoryService, TourService


class CategoryDetailView(TemplateView):
    template_name = "tours/category_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = CategoryService().get_by_slug_or_404(kwargs["slug"])
        context["category"] = category
        context["tours"] = TourService().list_by_category(category)
        return context
