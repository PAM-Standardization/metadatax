from django import forms
from django.contrib import admin
from django.forms import widgets
from django.utils.safestring import mark_safe
from django_extension.admin import ExtendedModelAdmin

from metadatax.acquisition.models import Project, Financing
from metadatax.acquisition.serializers import ProjectExportSerializer
from metadatax.common.models import Accessibility
from .inlines import CampaignInline, SiteInline, ProjectResponsiblePartiesInline


class ProjectForm(forms.ModelForm):
    accessibility = forms.CharField(
        widget=widgets.RadioSelect(choices=Accessibility.choices)
    )

    financing = forms.CharField(required=False, widget=widgets.RadioSelect(choices=Financing.choices))

    class Meta:
        model = Project
        fields = "__all__"


@admin.register(Project)
class ProjectAdmin(ExtendedModelAdmin):
    """Project presentation in DjangoAdmin"""
    actions = ["export", ]

    serializer = ProjectExportSerializer
    form = ProjectForm
    list_display = [
        "name",
        "list_responsible_parties",
        "accessibility",
        "doi",
        "project_type",
        "project_goal",
        "start_date",
        "end_date",
        "financing",
        "list_campaigns",
        "list_sites",
    ]
    search_fields = [
        "name",
        "project_goal",
        "doi",
    ]
    list_filter = [
        "accessibility",
        "project_type",
    ]
    filter_horizontal = [
        "related_bibliography",
    ]
    exclude = ("responsible_parties",)
    inlines = [
        ProjectResponsiblePartiesInline,
        CampaignInline,
        SiteInline,
    ]
    autocomplete_fields = [
        "project_type",
    ]

    @admin.display(description="Responsible parties")
    def list_responsible_parties(self, obj: Project) -> str:
        """Display readable list of responsible_parties"""
        return self.list_queryset(obj.responsible_parties.all())

    @admin.display(description="Campaigns")
    def list_campaigns(self, obj: Project) -> str:
        return mark_safe("<br/>".join([c.name for c in obj.campaigns.all()]))

    @admin.display(description="Sites")
    def list_sites(self, obj: Project) -> str:
        return mark_safe("<br/>".join([s.name for s in obj.sites.all()]))
