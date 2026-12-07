from django_extension.serializers import EnumField
from rest_framework import serializers

from metadatax.common.models import Responsibility
from .individual import IndividualSerializer
from .organisation import OrganisationSerializer


class ResponsibilitySerializer(serializers.ModelSerializer):
    role = EnumField(Responsibility.Role)
    individual = IndividualSerializer()
    organisation = OrganisationSerializer()

    class Meta:
        model = Responsibility
        fields = "__all__"
