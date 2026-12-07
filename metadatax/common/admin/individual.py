from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import Individual
from .inlines import IndividualEmployersInline


@admin.register(Individual)
class IndividualAdmin(ExtendedModelAdmin):
    list_display = [
        "id",
        "firstname",
        "lastname",
        "current_employers"
    ]
    search_fields = [
        "firstname",
        "lastname",
    ]
    inlines = [
        IndividualEmployersInline,
    ]

    @admin.display(description="Current employers")
    def current_employers(self, obj: Individual) -> str:
        return self.list_queryset(queryset=obj.employers.all(), allow_edit=True)
