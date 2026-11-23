from django_extension.schema.types import ExtendedNode
from graphene import ID, relay

from metadatax.common.schema import ResponsiblePartyNode
from metadatax.equipment.models import EquipmentModel


class EquipmentModelNode(ExtendedNode):
    id = ID(required=True)
    provider = ResponsiblePartyNode()

    class Meta:
        model = EquipmentModel
        fields = "__all__"
        filter_fields = {}
        interfaces = (relay.Node,)
