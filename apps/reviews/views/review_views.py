from django.views.generic import TemplateView

from apps.reviews.services import ReviewService


class ReviewListView(TemplateView):
    """/avaliacoes/ — todas as avaliações publicadas + resumo."""

    template_name = "reviews/review_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = ReviewService()
        context["reviews"] = service.list_published()
        context["summary"] = service.get_summary()
        return context
