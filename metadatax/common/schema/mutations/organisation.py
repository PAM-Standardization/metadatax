import graphene
from django import forms
from django.db import transaction
from django_extension.schema.mutations import ModelDeleteMutation
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Organisation
from .individual_organisation_relation import CreateIndividualOrganisationRelationMutation, \
    IndividualOrganisationRelationForm

__all__ = [
    'CreateOrganisationMutation',
    'UpdateOrganisationMutation',
    'DeleteOrganisationMutation',
]


class OrganisationCreateEmployeeMutation(DjangoModelFormMutation):
    class Meta:
        form_class = IndividualOrganisationRelationForm
        exclude_fields = ('organisation', 'id',)


class OrganisationForm(forms.ModelForm):
    class Meta:
        model = Organisation
        exclude = ('contact_info',)


class CreateOrganisationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = OrganisationForm
        exclude_fields = ('id',)

    class Input:
        employees = graphene.List(OrganisationCreateEmployeeMutation.Input)

    @classmethod
    @transaction.atomic
    def mutate_and_get_payload(cls, root, info, **input):
        employees = input.pop('employees')
        data: CreateOrganisationMutation = super().mutate_and_get_payload(root, info, **input)
        for employee in employees:
            employee['organisation'] = data.organisation.pk
            CreateIndividualOrganisationRelationMutation.mutate_and_get_payload(root, info, **employee)
        data.organisation.refresh_from_db()
        return data


class UpdateOrganisationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = OrganisationForm


class DeleteOrganisationMutation(ModelDeleteMutation):
    class Meta:
        model_class = Organisation
