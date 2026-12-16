from django.contrib import admin

from metadatax.common.models import IndividualOrganisationRelation


class IndividualEmployersInline(admin.TabularInline):
    extra = 0
    model = IndividualOrganisationRelation
    fk_name = "individual"
    verbose_name = "employer"
    verbose_name_plural = "employers"

    autocomplete_fields = [
        "organisation",
    ]


class OrganisationEmployeesInline(admin.TabularInline):
    extra = 0
    model = IndividualOrganisationRelation
    fk_name = "organisation"
    verbose_name = "employee"
    verbose_name_plural = "employees"

    autocomplete_fields = [
        "individual",
    ]
