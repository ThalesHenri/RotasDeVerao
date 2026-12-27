from django.contrib import admin

from apps.contact.models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "subject", "created_at", "is_answered")
    list_editable = ("is_answered",)
    list_filter = ("is_answered", "created_at")
    search_fields = ("name", "email", "phone", "message")
    readonly_fields = ("created_at", "updated_at")
