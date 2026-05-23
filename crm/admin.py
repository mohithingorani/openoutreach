from django.contrib import admin
from crm.models import Lead, Deal


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("public_identifier", "linkedin_url", "disqualified", "creation_date")
    list_filter = ("disqualified",)
    search_fields = ("public_identifier", "linkedin_url")


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ("lead", "campaign", "state", "outcome", "creation_date")
    list_filter = ("state", "outcome", "campaign")
    raw_id_fields = ("lead", "campaign")