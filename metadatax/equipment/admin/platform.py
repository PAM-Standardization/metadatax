from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.equipment.models import Platform
from metadatax.equipment.serializers.platform import PlatformSerializer


@admin.register(Platform)
class PlatformAdmin(ExtendedModelAdmin):
    actions = ["export", ]
    serializer = PlatformSerializer
    list_display = [
        "name",
        "type",
        "owner",
        "provider",
        "description",
    ]
    search_fields = [
        "name",
        "type__name",
        "provider__name",
        "owner__name",
    ]
    list_filter = [
        "type",
    ]
    autocomplete_fields = [
        "type",
        "provider",
        "owner",
    ]
    fieldsets = [
        (None, {
            'fields': [
                "owner",
                "provider",
                "type",
                "name",
                "description",
            ],
        }),
    ]
