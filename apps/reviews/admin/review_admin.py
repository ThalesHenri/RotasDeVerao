from django.contrib import admin

from apps.reviews.models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("author_name", "rating", "source", "reviewed_at", "is_published", "is_sample")
    list_editable = ("is_published",)
    list_filter = ("rating", "source", "is_published", "is_sample")
    search_fields = ("author_name", "text")
