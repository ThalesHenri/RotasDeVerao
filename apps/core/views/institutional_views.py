"""Páginas institucionais estáticas (Quem somos, Dicas, Privacidade, Termos)."""
from django.views.generic import TemplateView

from apps.core.models import Post


class AboutView(TemplateView):
    template_name = "core/about.html"


class TravelGuideView(TemplateView):
    """'Guia da Paraíba' / dicas de viagem."""

    template_name = "core/guide.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        posts = Post.objects.filter(status=Post.Status.PUBLISHED)
        context["featured_post"] = posts.first()
        context["posts"] = posts[1:] if posts.exists() else posts
        return context


class PrivacyPolicyView(TemplateView):
    template_name = "core/privacy.html"


class TermsOfUseView(TemplateView):
    template_name = "core/terms.html"
