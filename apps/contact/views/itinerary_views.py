"""/passeios/roteiro-personalizado/ — pedido de roteiro sob medida."""
from django.shortcuts import redirect
from django.views.generic import FormView

from apps.contact.forms import ItineraryRequestForm
from apps.contact.services import ItineraryRequestService


class ItineraryRequestView(FormView):
    template_name = "contact/itinerary.html"
    form_class = ItineraryRequestForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["steps"] = ItineraryRequestService.STEPS
        return context

    def form_valid(self, form):
        _, whatsapp_link = ItineraryRequestService().register(form.to_model_data())
        return redirect(whatsapp_link)
