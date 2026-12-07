from rest_framework import serializers

from metadatax.common.serializers import ResponsibilitySerializer
from metadatax.equipment.models import Platform
from .platform_type import PlatformTypeSerializer


class PlatformSerializer(serializers.ModelSerializer):
    type = PlatformTypeSerializer()
    responsible_parties = ResponsibilitySerializer(many=True)

    class Meta:
        model = Platform
        fields = "__all__"
