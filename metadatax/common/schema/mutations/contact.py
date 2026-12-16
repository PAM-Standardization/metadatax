from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation
from graphene_django.types import ErrorType

from metadatax.common.models import Contact, Individual, Organisation

__all__ = [
    'CreateContactMutation',
    'UpdateContactMutation',
    'DeleteContactMutation',
]


class CreateContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        exclude = ('id',)


class CreateContactMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateContactForm
        exclude_fields = ('id',)

    class Input:
        individual = graphene.ID()
        organisation = graphene.ID()

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        party: Individual | Organisation | None = None
        if kwargs.get('individual'):
            party = Individual.objects.get(pk=kwargs.pop('individual'))
        if kwargs.get('organisation'):
            if party:
                return cls(
                    errors=[ErrorType(field='organisation', messages=['Cannot give individual and organisation'])])
            party = Organisation.objects.get(pk=kwargs.pop('organisation'))
        if not party:
            return cls(errors=[ErrorType(field='organisation', messages=['Should give individual or organisation'])])
        data = super().mutate_and_get_payload(root, info, **kwargs)

        party.contact_info.add(data.contact)
        data.contact.refresh_from_db()
        return data


class UpdateContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'


class UpdateContactMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateContactForm


class DeleteContactMutation(ModelDeleteMutation):
    class Meta:
        model_class = Contact
