import graphene
from django_extension.schema.types import ExtendedNode
import graphene_django_optimizer

from metadatax.common.schema import ResponsibilityNode
from metadatax.equipment.models import Maintenance
from .maintenance_type import MaintenanceTypeNode


class MaintenanceNode(ExtendedNode):
    type = graphene.NonNull(MaintenanceTypeNode)

    class Meta:
        model = Maintenance
        fields = "__all__"
        filter_fields = {
            "id": ["exact", "in"],
            "type_id": ["exact", "in"],
            "platform_id": ["exact", "in"],
            "equipment_id": ["exact", "in"],
            "date": ["exact", "lt", "lte", "gt", "gte"],
        }

    responsible_parties = graphene.List(ResponsibilityNode)

    @graphene_django_optimizer.resolver_hints()
    def resolve_responsible_parties(self: Maintenance, info):
        return self.responsible_parties.all()
