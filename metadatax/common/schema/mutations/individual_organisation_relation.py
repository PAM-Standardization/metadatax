from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import IndividualOrganisationRelation

__all__ = [
    'CreateIndividualOrganisationRelationMutation',
    'UpdateIndividualOrganisationRelationMutation',
    'DeleteIndividualOrganisationRelationMutation',

    'IndividualOrganisationRelationForm'
]


class IndividualOrganisationRelationForm(forms.ModelForm):
    class Meta:
        model = IndividualOrganisationRelation
        exclude = ('id',)


class CreateIndividualOrganisationRelationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm
        exclude_fields = ('id',)


class UpdateIndividualOrganisationRelationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm


class DeleteIndividualOrganisationRelationMutation(ModelDeleteMutation):
    class Meta:
        model_class = IndividualOrganisationRelation
