import graphene
from django import forms
from django.db import transaction
from django_extension.schema.mutations import ModelDeleteMutation
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Individual
from .individual_organisation_relation import CreateIndividualOrganisationRelationMutation, \
    IndividualOrganisationRelationForm

__all__ = [
    'CreateIndividualMutation',
    'UpdateIndividualMutation',
    'DeleteIndividualMutation',
]


class IndividualCreateEmployerMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm
        exclude_fields = ('individual', 'id',)


class IndividualForm(forms.ModelForm):
    class Meta:
        model = Individual
        exclude = ('contact_info',)


class CreateIndividualMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualForm
        exclude_fields = ('id',)

    class Input:
        employers = graphene.List(IndividualCreateEmployerMutation.Input)

    @classmethod
    @transaction.atomic
    def mutate_and_get_payload(cls, root, info, **input):
        employers = input.pop('employers')
        data: CreateIndividualMutation = super().mutate_and_get_payload(root, info, **input)
        for employer in employers:
            employer['individual'] = data.individual.pk
            CreateIndividualOrganisationRelationMutation.mutate_and_get_payload(root, info, **employer)
        data.individual.refresh_from_db()
        return data


class UpdateIndividualMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualForm


class DeleteIndividualMutation(ModelDeleteMutation):
    class Meta:
        model_class = Individual
