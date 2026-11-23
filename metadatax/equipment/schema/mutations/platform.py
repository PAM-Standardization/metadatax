from django import forms
from graphene import Field
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.equipment.models import Platform
from ..nodes import PlatformNode


class PlatformForm(forms.ModelForm):
    class Meta:
        model = Platform
        fields = '__all__'


class PlatformMutation(DjangoModelFormMutation):
    Platform = Field(PlatformNode)

    class Meta:
        form_class = PlatformForm
