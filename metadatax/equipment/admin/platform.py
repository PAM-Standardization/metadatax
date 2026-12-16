from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.equipment.models import Platform
from metadatax.equipment.serializers.platform import PlatformSerializer


class PlatformResponsiblePartiesInline(admin.TabularInline):
    model = Platform.responsible_parties.through
    extra = 0
    verbose_name = 'Responsible party'
    verbose_name_plural = 'Responsible parties'


@admin.register(Platform)
class PlatformAdmin(ExtendedModelAdmin):
    actions = ["export", ]
    serializer = PlatformSerializer
    list_display = [
        "name",
        "type",
        "list_responsible_parties",
        "description",
    ]
    search_fields = [
        "name",
        "type__name",
        "responsible_parties__organisation__name",
        "responsible_parties__individual__firstname",
        "responsible_parties__individual__lastname",
    ]
    list_filter = [
        "type",
    ]
    autocomplete_fields = [
        "type",
    ]
    fieldsets = [
        (None, {
            'fields': [
                "type",
                "name",
                "description",
            ],
        }),
    ]
    inlines = [
        PlatformResponsiblePartiesInline
    ]

    @admin.display(description='Responsible parties')
    def list_responsible_parties(self, obj: Platform):
        return self.list_queryset(obj.responsible_parties.all())
