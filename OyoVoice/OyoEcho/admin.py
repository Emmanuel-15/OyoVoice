from django.contrib import admin
from .models import Achievement

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "date",
        "created_at",
    )

    list_filter = ("category", "status")

    search_fields = ("title", "summary", "description")

    ordering = ("-created_at",)
