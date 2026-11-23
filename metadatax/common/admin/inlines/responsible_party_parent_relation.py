from django.contrib import admin

from metadatax.common.models import ResponsiblePartyParentRelation


class ResponsiblePartyParentRelationInline(admin.TabularInline):
    extra = 0
    model = ResponsiblePartyParentRelation
    fk_name = "child"
    verbose_name = "parent"
    verbose_name_plural = "parents"

    autocomplete_fields = [
        "parent",
    ]
