from django import forms
from django.db import transaction
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import ResponsibleParty, ContactInfo, ResponsiblePartyParentRelation, OnlineResource, \
    Address, Telephone
from ..enums import ResponsiblePartyKindEnum, TelephoneKindEnum

__all__ = (
    "CreateResponsiblePartyMutation",
)


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ('contact_info',)


class AddressMutation(DjangoModelFormMutation):
    class Meta:
        form_class = AddressForm
        exclude_fields = ('electronic_mail_address',)

    class Input:
        electronic_mail_address = graphene.List(graphene.String)


class TelephoneForm(forms.ModelForm):
    class Meta:
        model = Telephone
        exclude = ('contact_info',)


class TelephoneMutation(DjangoModelFormMutation):
    class Meta:
        form_class = TelephoneForm
        exclude_fields = ('kind',)

    class Input:
        kind = TelephoneKindEnum(required=True)


class OnlineResourceForm(forms.ModelForm):
    class Meta:
        model = OnlineResource
        exclude = ('contact_info',)


class OnlineResourceMutation(DjangoModelFormMutation):
    class Meta:
        form_class = OnlineResourceForm
        exclude_fields = ('kind',)


class ContactInfoForm(forms.ModelForm):
    class Meta:
        model = ContactInfo
        fields = "__all__"


#         TODO: all relative fields
class ContactInfoMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ContactInfoForm

    class Input:
        online_resources = graphene.List(OnlineResourceMutation.Input)
        phone_numbers = graphene.List(TelephoneMutation.Input)
        addresses = graphene.List(AddressMutation.Input)

    @classmethod
    @transaction.atomic
    def mutate_and_get_payload(cls, root, info, **input):
        online_resources = input.pop('online_resources')
        phone_numbers = input.pop('phone_numbers')
        addresses = input.pop('addresses')
        data: ContactInfoMutation = super().mutate_and_get_payload(root, info, **input)
        for resource in online_resources:
            resource['contact_info'] = data.contact_info.pk
            OnlineResourceMutation.mutate_and_get_payload(root, info, **resource)
        for telephone in phone_numbers:
            telephone['contact_info'] = data.contact_info.pk
            TelephoneMutation.mutate_and_get_payload(root, info, **telephone)
        for address in addresses:
            address['contact_info'] = data.contact_info.pk
            AddressMutation.mutate_and_get_payload(root, info, **address)
        data.contact_info.refresh_from_db()
        return data


class ResponsiblePartyParentRelationForm(forms.ModelForm):
    class Meta:
        model = ResponsiblePartyParentRelation
        exclude = ('child',)


class ResponsiblePartyParentRelationMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyParentRelationForm
        fields = "__all__"


class ResponsiblePartyForm(forms.ModelForm):
    class Meta:
        model = ResponsibleParty
        fields = "__all__"


class CreateResponsiblePartyMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ResponsiblePartyForm
        exclude_fields = ('contact_info', 'parents', 'kind')

    class Input:
        kind = ResponsiblePartyKindEnum(required=True)
        contact_info = ContactInfoMutation.Input()
        parents = graphene.List(ResponsiblePartyParentRelationMutation.Input)

    @classmethod
    @transaction.atomic
    def mutate_and_get_payload(cls, root, info, **input):
        input['contact_info'] = ContactInfoMutation.mutate_and_get_payload(root, info, **input['contact_info'])
        parents = input.pop('parents')
        data: CreateResponsiblePartyMutation = super().mutate_and_get_payload(root, info, **input)
        for parent in parents:
            parent['child'] = data.responsible_party.pk
            ResponsiblePartyParentRelationMutation.mutate_and_get_payload(root, info, **parent)
        data.responsible_party.refresh_from_db()
        return data
