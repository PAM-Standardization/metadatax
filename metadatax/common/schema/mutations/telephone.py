from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Telephone
from ..enums import NumberTypeEnum

__all__ = [
    'CreateTelephoneMutation',
    'UpdateTelephoneMutation',
    'DeleteTelephoneMutation',
]


class CreateTelephoneForm(forms.ModelForm):
    class Meta:
        model = Telephone
        exclude = ('id',)


class CreateTelephoneMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateTelephoneForm
        exclude_fields = ('id', 'kind')

    class Input:
        kind = NumberTypeEnum(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['kind'] = kwargs.get('kind').value

        return super().mutate_and_get_payload(root, info, **kwargs)


class UpdateTelephoneForm(forms.ModelForm):
    class Meta:
        model = Telephone
        exclude = ('contact_info',)


class UpdateTelephoneMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateTelephoneForm
        exclude_fields = ('kind',)

    class Input:
        kind = NumberTypeEnum(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['kind'] = kwargs.get('kind').value

        return super().mutate_and_get_payload(root, info, **kwargs)


class DeleteTelephoneMutation(ModelDeleteMutation):
    class Meta:
        model_class = Telephone
