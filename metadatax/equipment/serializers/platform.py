from rest_framework import serializers

from metadatax.common.serializers import ResponsiblePartySerializer
from metadatax.equipment.models import Platform
from .platform_type import PlatformTypeSerializer


class PlatformSerializer(serializers.ModelSerializer):
    owner = ResponsiblePartySerializer()
    provider = ResponsiblePartySerializer()
    type = PlatformTypeSerializer()

    class Meta:
        model = Platform
        fields = "__all__"
