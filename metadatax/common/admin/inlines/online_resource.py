from django.contrib import admin

from metadatax.common.models import OnlineResource


class OnlineResourceInline(admin.TabularInline):
    extra = 0
    model = OnlineResource
