"""View da página inicial — fina: só delega ao HomeService e renderiza."""
from django.views.generic import TemplateView

from apps.core.services.home_service import HomeService


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(HomeService().get_context())
        return context
