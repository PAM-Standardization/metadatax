from django import forms
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import ResponsibleParty


class ResponsiblePartyForm(forms.ModelForm):
    class Meta:
        model = ResponsibleParty
        fields = "__all__"


class ResponsiblePartyMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyForm
