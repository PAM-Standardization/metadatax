from django import forms
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Responsibility

__all__ = [
    'ResponsibilityMutation',
]


class ResponsibilityForm(forms.ModelForm):
    class Meta:
        model = Responsibility
        fields = '__all__'


class ResponsibilityMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsibilityForm
