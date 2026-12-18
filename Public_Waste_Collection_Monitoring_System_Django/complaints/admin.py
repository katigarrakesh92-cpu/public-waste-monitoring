from django.contrib import admin
from .models import Complaint, StatusUpdate

class StatusUpdateInline(admin.TabularInline):
    model = StatusUpdate
    extra = 0
    readonly_fields = ("changed_at",)

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("reference_id", "category", "location_text", "status", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("reference_id", "location_text", "description")
    readonly_fields = ("reference_id", "created_at", "updated_at")
    inlines = [StatusUpdateInline]

@admin.register(StatusUpdate)
class StatusUpdateAdmin(admin.ModelAdmin):
    list_display = ("complaint", "status", "changed_at")
    readonly_fields = ("changed_at",)
