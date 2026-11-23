from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import ResponsibleParty, ContactInfo
from .inlines import AddressInline, ResponsiblePartyParentRelationInline, OnlineResourceInline, TelephoneInline


@admin.register(ResponsibleParty)
class ResponsiblePartyAdmin(ExtendedModelAdmin):
    list_display = [
        "id",
        "kind",
        "name",
        "external_id",
        "display_parents",
        "position",
    ]
    search_fields = [
        "name",
        "external_id",
    ]
    list_filter = [
        "kind",
    ]
    inlines = [
        ResponsiblePartyParentRelationInline,
    ]

    @admin.display(description="Parent organizations")
    def display_parents(self, obj: ResponsibleParty) -> str:
        """Display readable list of responsible_parties"""
        return self.list_queryset(queryset=obj.parents.all(), allow_edit=True)


@admin.register(ContactInfo)
class ContactInfoAdmin(ExtendedModelAdmin):
    hidden = True
    inlines = [
        OnlineResourceInline,
        TelephoneInline,
        AddressInline,
    ]
