from rest_framework import serializers

from metadatax.equipment.models import Maintenance
from .maintenance_type import MaintenanceTypeSerializer
from ...common.serializers import ResponsibilitySerializer


class MaintenanceSerializer(serializers.ModelSerializer):
    type = MaintenanceTypeSerializer(read_only=True)
    responsible_parties = ResponsibilitySerializer(many=True)

    class Meta:
        model = Maintenance
        exclude = ["platform", "equipment"]
