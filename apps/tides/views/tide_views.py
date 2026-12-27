from django.views.generic import TemplateView

from apps.tides.services import TideEntryService


class TideTableView(TemplateView):
    template_name = "tides/tide_table.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = TideEntryService()
        context["days"] = service.get_upcoming_by_day()
        context["official_source_url"] = service.OFFICIAL_SOURCE_URL
        return context
