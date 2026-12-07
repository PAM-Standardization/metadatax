from django.contrib import admin
from django_extension.admin import ExtendedModelAdmin

from metadatax.common.models import Responsibility


@admin.register(Responsibility)
class ResponsibilityAdmin(ExtendedModelAdmin):
    list_display = [
        "id",
        "role",
        "party",
    ]
    search_fields = [
        "role",
        "individual__firstname",
        "individual__lastname",
        "organisation__name",
    ]
    list_filter = [
        "role",
    ]
