from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import Address

__all__ = [
    'CreateAddressMutation',
    'UpdateAddressMutation',
    'DeleteAddressMutation',
]


class CreateAddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ('id',)


class CreateAddressMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateAddressForm
        exclude_fields = ('delivery_point', 'electronic_mail_address', 'id',)

    class Input:
        delivery_point = graphene.List(graphene.String)
        electronic_mail_address = graphene.List(graphene.String)


class UpdateAddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ('contact_info',)


class UpdateAddressMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateAddressForm
        exclude_fields = ('delivery_point', 'electronic_mail_address',)

    class Input:
        delivery_point = graphene.List(graphene.String)
        electronic_mail_address = graphene.List(graphene.String)


class DeleteAddressMutation(ModelDeleteMutation):
    class Meta:
        model_class = Address
