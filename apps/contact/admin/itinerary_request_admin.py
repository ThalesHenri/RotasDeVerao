from django.contrib import admin

from apps.contact.models import ItineraryRequest


@admin.register(ItineraryRequest)
class ItineraryRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "arrival_date", "departure_date", "adults", "children", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "arrival_date")
    search_fields = ("name", "phone", "email", "interests")
    readonly_fields = ("created_at", "updated_at")
