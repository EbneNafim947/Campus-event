from django.contrib import admin
from .models import AccessibilityFeature, Event, AdjustmentRequest

admin.site.register(AccessibilityFeature)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "venue", "start_time", "published")
    filter_horizontal = ("features",)


@admin.register(AdjustmentRequest)
class AdjustmentRequestAdmin(admin.ModelAdmin):
    list_display = ("student", "event", "request_type", "status")
    list_filter = ("status",)
