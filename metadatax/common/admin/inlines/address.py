from django.contrib import admin

from metadatax.common.models import Address


class AddressInline(admin.TabularInline):
    extra = 0
    model = Address
