from django_extension.serializers import EnumField
from rest_framework import serializers

from metadatax.common.models import ContactRelation, Role
from .responsible_party import ResponsiblePartySerializer


class ContactRoleSerializer(serializers.ModelSerializer):
    role = EnumField(Role)
    contact = ResponsiblePartySerializer()

    class Meta:
        model = ContactRelation
        fields = "__all__"
