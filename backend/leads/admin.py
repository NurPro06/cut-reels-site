from django.contrib import admin

from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "reels_count", "status", "created_at")
    list_filter = ("status", "reels_count", "created_at")
    list_editable = ("status",)
    search_fields = ("name", "phone", "comment")
    readonly_fields = ("created_at",)
