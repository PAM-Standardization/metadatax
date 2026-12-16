from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.equipment.models import Maintenance


class MaintenanceResponsiblePartiesInline(admin.TabularInline):
    model = Maintenance.responsible_parties.through
    extra = 0
    verbose_name = 'Responsible party'
    verbose_name_plural = 'Responsible parties'


@admin.register(Maintenance)
class MaintenanceAdmin(ExtendedModelAdmin):
    list_display = [
        "type",
        "date",
        "platform",
        "equipment",
        "description",
        "list_responsible_parties",
    ]
    search_fields = [
        "type__name",
        "platform__type__name",
        "platform__name",
        "equipment__serial_number",
        "equipment__model__name",
        "equipment__name",
        "responsible_parties__organisation__name",
        "responsible_parties__individual__firstname",
        "responsible_parties__individual__lastname",
    ]
    autocomplete_fields = [
        "type",
        "platform",
        "equipment",
    ]
    filter_horizontal = ["responsible_parties", ]
    inlines = [
        MaintenanceResponsiblePartiesInline
    ]

    @admin.display(description='Responsible parties')
    def list_responsible_parties(self, obj: Maintenance):
        return self.list_queryset(obj.responsible_parties.all())
