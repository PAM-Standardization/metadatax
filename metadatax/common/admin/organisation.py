from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import Organisation
from .inlines import OrganisationEmployeesInline


@admin.register(Organisation)
class OrganisationAdmin(ExtendedModelAdmin):
    list_display = [
        "id",
        "name",
        "current_employees"
    ]
    search_fields = [
        "name",
    ]
    inlines = [
        OrganisationEmployeesInline,
    ]

    @admin.display(description="Current employees")
    def current_employees(self, obj: Organisation) -> str:
        return self.list_queryset(queryset=obj.employees.all(), allow_edit=True)
