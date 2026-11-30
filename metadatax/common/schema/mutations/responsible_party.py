from django import forms
from django.db import transaction
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import ResponsibleParty
from ..enums import ResponsiblePartyKindEnum
from .responsible_party_parent import CreateResponsiblePartyParentMutation, ResponsiblePartyParentForm

__all__ = [
    'CreateResponsiblePartyMutation',
    'UpdateResponsiblePartyMutation',
    'DeleteResponsiblePartyMutation',
]


class ResponsiblePartyCreateParentMutation(CreateResponsiblePartyParentMutation, DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyParentForm
        exclude_fields = ('child', 'id', 'responsible_party',)

    class Input:
        pass


class ResponsiblePartyForm(forms.ModelForm):
    class Meta:
        model = ResponsibleParty
        exclude = ('contact_info',)


class CreateResponsiblePartyMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyForm
        exclude_fields = ('parents', 'kind', 'id',)

    class Input:
        kind = ResponsiblePartyKindEnum(required=True)
        parents = graphene.List(ResponsiblePartyCreateParentMutation.Input)

    @classmethod
    @transaction.atomic
    def mutate_and_get_payload(cls, root, info, **input):
        parents = input.pop('parents')
        input['kind'] = input.get('kind').value
        data: CreateResponsiblePartyMutation = super().mutate_and_get_payload(root, info, **input)
        for parent in parents:
            parent['responsible_party'] = data.responsibleParty.pk
            ResponsiblePartyCreateParentMutation.mutate_and_get_payload(root, info, **parent)
        data.responsibleParty.refresh_from_db()
        return data


class UpdateResponsiblePartyMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyForm
        exclude_fields = ('parents', 'kind',)

    class Input:
        kind = ResponsiblePartyKindEnum(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **input):
        input['kind'] = input.get('kind').value
        return super().mutate_and_get_payload(root, info, **input)


class DeleteResponsiblePartyMutation(ModelDeleteMutation):
    class Meta:
        model_class = ResponsibleParty
