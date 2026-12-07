from rest_framework import serializers

from metadatax.common.models import Individual
from .contact import ContactSerializer


class IndividualSerializer(serializers.ModelSerializer):
    contact_info = ContactSerializer(many=True)

    class Meta:
        model = Individual
        fields = "__all__"
