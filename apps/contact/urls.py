from django.urls import path

from . import views

app_name = "contact"

urlpatterns = [
    path("contato/", views.ContactView.as_view(), name="contact"),
    # Mesma URL do site original. Ver a ordem dos includes em config/urls.py.
    path("passeios/roteiro-personalizado/", views.ItineraryRequestView.as_view(), name="itinerary"),
]
