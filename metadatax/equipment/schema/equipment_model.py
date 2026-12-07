from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.schema import ResponsibilityNode
from metadatax.equipment.models import EquipmentModel


class EquipmentModelNode(ExtendedNode):
    id = graphene.ID(required=True)
    distributor = graphene.NonNull(ResponsibilityNode)

    class Meta:
        model = EquipmentModel
        fields = "__all__"
        filter_fields = {}
