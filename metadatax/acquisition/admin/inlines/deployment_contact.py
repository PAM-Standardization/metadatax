from django.contrib import admin

from metadatax.acquisition.models import Deployment


class DeploymentContactInline(admin.TabularInline):
    model = Deployment.contacts.through
    extra = 1
    verbose_name = 'Contact'
    verbose_name_plural = 'Contacts'
