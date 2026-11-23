from django import forms
import graphene
from graphene import Field
from graphene_django.forms.mutation import DjangoModelFormMutation
from graphene_django.types import ErrorType

from metadatax.common.models import ContactRelation
from ..nodes import ContactRelationNode


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactRelation
        fields = '__all__'


class ContactMutation(DjangoModelFormMutation):
    class Meta:
        form_class = ContactForm

    contact = Field(ContactRelationNode)
    errors = graphene.List(ErrorType)
