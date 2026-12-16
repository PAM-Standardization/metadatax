from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import Organisation, IndividualOrganisationRelation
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
        def rel_to_str(rel: IndividualOrganisationRelation):
            return str(rel.individual)

        # noinspection bad-argument-type
        return self.list_queryset(
            queryset=obj.employees.all(),
            to_str=rel_to_str
        )
