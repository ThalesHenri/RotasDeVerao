from django.contrib import admin

from apps.tours.models import Combo, ComboDay


class ComboDayInline(admin.TabularInline):
    """Os dias do roteiro são editados dentro do próprio combo."""

    model = ComboDay
    extra = 1
    autocomplete_fields = ("tour",)


@admin.register(Combo)
class ComboAdmin(admin.ModelAdmin):
    list_display = ("name", "days_count", "price_individual", "price_couple", "is_active", "order")
    list_editable = ("is_active", "order")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ComboDayInline]
