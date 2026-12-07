from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import OnlineResource

__all__ = [
    'CreateOnlineResourceMutation',
    'UpdateOnlineResourceMutation',
    'DeleteOnlineResourceMutation',
]


class CreateOnlineResourceForm(forms.ModelForm):
    class Meta:
        model = OnlineResource
        exclude = ('id',)


class CreateOnlineResourceMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateOnlineResourceForm
        exclude_fields = ('id',)


class UpdateOnlineResourceForm(forms.ModelForm):
    class Meta:
        model = OnlineResource
        exclude = ('contact_info',)


class UpdateOnlineResourceMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateOnlineResourceForm


class DeleteOnlineResourceMutation(ModelDeleteMutation):
    class Meta:
        model_class = OnlineResource
