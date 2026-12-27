"""Views de combos: /combos/ e /combos/<slug>/."""
from django.views.generic import TemplateView

from apps.tours.services import ComboService


class ComboListView(TemplateView):
    template_name = "tours/combo_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["combos"] = ComboService().list_active()
        return context


class ComboDetailView(TemplateView):
    template_name = "tours/combo_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(ComboService().get_detail_context(kwargs["slug"]))
        return context
