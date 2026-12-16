from django import forms
from graphene import Field
from graphene_django.forms.mutation import DjangoModelFormMutation

from metadatax.equipment.models import Equipment
from ..nodes import EquipmentNode


class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = '__all__'


class EquipmentMutation(DjangoModelFormMutation):
    Equipment = Field(EquipmentNode)

    class Meta:
        form_class = EquipmentForm
