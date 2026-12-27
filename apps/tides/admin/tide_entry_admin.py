from django.contrib import admin

from apps.tides.models import TideEntry


@admin.register(TideEntry)
class TideEntryAdmin(admin.ModelAdmin):
    list_display = ("date", "time", "kind", "height_m", "location")
    list_filter = ("kind", "location")
    date_hierarchy = "date"
