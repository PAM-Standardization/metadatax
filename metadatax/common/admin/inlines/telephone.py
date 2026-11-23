from django.contrib import admin

from metadatax.common.models import Telephone


class TelephoneInline(admin.TabularInline):
    extra = 0
    model = Telephone
