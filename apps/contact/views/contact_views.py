"""
/contato/ — formulário que salva o lead e redireciona para o WhatsApp.

A view só valida o form e delega a gravação ao service (padrão PRG:
Post/Redirect/Get, evitando reenvio ao atualizar a página).
"""
from django.contrib import messages
from django.shortcuts import redirect
from django.views.generic import FormView

from apps.contact.forms import ContactMessageForm
from apps.contact.services import ContactMessageService


class ContactView(FormView):
    template_name = "contact/contact.html"
    form_class = ContactMessageForm

    def form_valid(self, form):
        _, whatsapp_link = ContactMessageService().register(form.cleaned_data)
        messages.success(self.request, "Mensagem recebida! Vamos continuar pelo WhatsApp.")
        return redirect(whatsapp_link)
