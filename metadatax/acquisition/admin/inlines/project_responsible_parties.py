from django.contrib import admin

from metadatax.acquisition.models import Project


class ProjectResponsiblePartiesInline(admin.TabularInline):
    model = Project.responsible_parties.through
    extra = 0
    min_num = 1
    verbose_name = 'Responsible party'
    verbose_name_plural = 'Responsible parties'
