from django.contrib import admin

from apps.tours.models import Tour


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "modality", "price_cash", "is_featured", "is_active", "order")
    list_editable = ("is_featured", "is_active", "order")
    list_filter = ("modality", "city", "categories", "is_featured", "is_active", "tide_dependent")
    search_fields = ("name", "city", "short_description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("categories",)
    fieldsets = (
        ("Identificação", {"fields": ("name", "slug", "categories", "city")}),
        ("Logística", {"fields": ("modality", "duration", "tide_dependent", "return_time", "max_people")}),
        ("Preço", {"fields": ("price_cash", "price_installments", "installments", "price_note", "price_on_request")}),
        ("Conteúdo", {"fields": ("short_description", "description", "highlights", "includes", "image", "cover_color")}),
        ("Vitrine", {"fields": ("is_featured", "is_active", "order")}),
    )
