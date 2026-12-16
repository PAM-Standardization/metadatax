from django.contrib import admin

from metadatax.acquisition.models import Deployment


class DeploymentResponsiblePartiesInline(admin.TabularInline):
    model = Deployment.responsible_parties.through
    extra = 1
    verbose_name = 'Responsible party'
    verbose_name_plural = 'Responsible parties'
