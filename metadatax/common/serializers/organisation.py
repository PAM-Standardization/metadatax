from rest_framework import serializers

from metadatax.common.models import Organisation
from .contact import ContactSerializer


class OrganisationSerializer(serializers.ModelSerializer):
    contact_info = ContactSerializer(many=True)

    class Meta:
        model = Organisation
        fields = "__all__"
