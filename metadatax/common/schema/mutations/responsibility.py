from django import forms
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Responsibility

__all__ = [
    'CreateResponsibilityMutation',
]


class ResponsibilityForm(forms.ModelForm):
    class Meta:
        model = Responsibility
        fields = '__all__'


class CreateResponsibilityMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsibilityForm
        exclude_fields = ('id',)
