from django import forms
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import ContactInfo, ResponsibleParty


class ContactInfoForm(forms.ModelForm):
    class Meta:
        model = ContactInfo
        fields = '__all__'


class ContactInfoMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ContactInfoForm
        exclude_fields = ('id',)

    class Input:
        responsible_party = graphene.ID(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['id'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        ).get_or_create_contact_info()

        return super().mutate_and_get_payload(root, info, **kwargs)
