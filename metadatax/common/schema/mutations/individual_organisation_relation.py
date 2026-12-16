from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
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
        fields = '__all__'


class CreateIndividualOrganisationRelationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm
        exclude_fields = ('id',)


class UpdateIndividualOrganisationRelationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm

    class Input:
        id = graphene.ID(required=True)


class DeleteIndividualOrganisationRelationMutation(ModelDeleteMutation):
    class Meta:
        model_class = IndividualOrganisationRelation
