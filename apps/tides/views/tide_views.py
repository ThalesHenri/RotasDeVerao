import threading

from django.http import JsonResponse
from django.views.generic import TemplateView

from apps.tides.services import TideEntryService


class TideTableView(TemplateView):
    template_name = "tides/tide_table.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = TideEntryService()
        context["days"] = service.get_upcoming_by_day()
        context["official_source_url"] = service.OFFICIAL_SOURCE_URL
        sync = service.get_sync_status()
        context["tide_sync_status"] = sync["status"]
        context["tide_sync_progress"] = sync
        return context


class TideStatusView(TemplateView):
    def get(self, request, *args, **kwargs):
        service = TideEntryService()
        sync = service.get_sync_status()

        if sync["status"] in ("loading", "error"):
            thread = threading.Thread(target=service.sync_now, name="tabua-mare-status-sync", daemon=True)
            thread.start()

        return JsonResponse(service.get_sync_status())
