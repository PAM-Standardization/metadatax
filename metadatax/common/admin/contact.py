from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import Contact
from .inlines import AddressInline, OnlineResourceInline, TelephoneInline


@admin.register(Contact)
class ContactAdmin(ExtendedModelAdmin):
    hidden = True
    inlines = [
        OnlineResourceInline,
        TelephoneInline,
        AddressInline,
    ]
