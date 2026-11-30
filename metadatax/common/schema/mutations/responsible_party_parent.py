from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import ResponsiblePartyParentRelation, ResponsibleParty


class ResponsiblePartyParentForm(forms.ModelForm):
    class Meta:
        model = ResponsiblePartyParentRelation
        exclude = ('id',)


class CreateResponsiblePartyParentMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyParentForm
        exclude_fields = ('child', 'id',)

    class Input:
        responsible_party = graphene.ID(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['child'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        )

        return super().mutate_and_get_payload(root, info, **kwargs)


class UpdateResponsiblePartyParentMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyParentForm
        exclude_fields = ('child',)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['child'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        )

        return super().mutate_and_get_payload(root, info, **kwargs)


class DeleteResponsiblePartyParentMutation(ModelDeleteMutation):
    class Meta:
        model_class = ResponsiblePartyParentRelation
