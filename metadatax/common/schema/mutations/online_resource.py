from django import forms
from django_extension.schema.mutations import ModelDeleteMutation
import graphene
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.common.models import OnlineResource, ResponsibleParty


class CreateOnlineResourceForm(forms.ModelForm):
    class Meta:
        model = OnlineResource
        exclude = ('id',)


class CreateOnlineResourceMutation(DjangoModelFormMutation):
    class Meta:
        form_class = CreateOnlineResourceForm
        exclude_fields = ('contact_info', 'id',)

    class Input:
        responsible_party = graphene.ID(required=True)

    @classmethod
    def mutate_and_get_payload(cls, root, info, **kwargs):
        kwargs['contact_info'] = ResponsibleParty.objects.get(
            pk=kwargs.get('responsible_party')
        ).get_or_create_contact_info()

        return super().mutate_and_get_payload(root, info, **kwargs)


class UpdateOnlineResourceForm(forms.ModelForm):
    class Meta:
        model = OnlineResource
        exclude = ('contact_info',)


class UpdateOnlineResourceMutation(DjangoModelFormMutation):
    class Meta:
        form_class = UpdateOnlineResourceForm


class DeleteOnlineResourceMutation(ModelDeleteMutation):
    class Meta:
        model_class = OnlineResource
