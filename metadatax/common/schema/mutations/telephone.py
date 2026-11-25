from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Telephone, ResponsibleParty
from ..enums import TelephoneKindEnum


class CreateTelephoneForm(forms.ModelForm):
    class Meta:
        model = Telephone
        exclude = ('id',)


class CreateTelephoneMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateTelephoneForm
        exclude_fields = ('contact_info', 'id', 'kind')

    class Input:
        responsible_party = graphene.ID(required=True)
        kind = TelephoneKindEnum(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['contact_info'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        ).get_or_create_contact_info()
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
        kind = TelephoneKindEnum(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['kind'] = kwargs.get('kind').value

        return super().mutate_and_get_payload(root, info, **kwargs)


class DeleteTelephoneMutation(ModelDeleteMutation):
    class Meta:
        model_class = Telephone
