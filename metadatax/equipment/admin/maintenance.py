from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.equipment.models import Maintenance


@admin.register(Maintenance)
class MaintenanceAdmin(ExtendedModelAdmin):
    list_display = [
        "type",
        "date",
        "platform",
        "equipment",
        "description",
        "maintainer",
    ]
    search_fields = [
        "type__name",
        "platform__type__name",
        "platform__name",
        "equipment__serial_number",
        "equipment__model__name",
        "equipment__name",
        "maintainer__name",
    ]
    autocomplete_fields = [
        "type",
        "maintainer",
        "platform",
        "equipment",
    ]
