from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Address, ResponsibleParty


class CreateAddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ('id',)


class CreateAddressMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateAddressForm
        exclude_fields = ('contact_info', 'electronic_mail_address', 'id',)

    class Input:
        electronic_mail_address = graphene.List(graphene.String)
        responsible_party = graphene.ID(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['contact_info'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        ).get_or_create_contact_info()

        return super().mutate_and_get_payload(root, info, **kwargs)


class UpdateAddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ('contact_info',)


class UpdateAddressMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateAddressForm
        exclude_fields = ('electronic_mail_address',)

    class Input:
        electronic_mail_address = graphene.List(graphene.String)


class DeleteAddressMutation(ModelDeleteMutation):
    class Meta:
        model_class = Address
