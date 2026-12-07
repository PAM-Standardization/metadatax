import graphene
from django_extension.schema.types import ExtendedNode
import graphene_django_optimizer

from metadatax.acquisition.models import Deployment
from metadatax.common.schema import ResponsibilityNode
from .deployment_mobile_position import DeploymentMobilePositionNode


class DeploymentNode(ExtendedNode):
    mobile_positions = graphene.List(DeploymentMobilePositionNode)

    responsible_parties = graphene.List(ResponsibilityNode)

    class Meta:
        model = Deployment
        fields = "__all__"
        filter_fields = {
            "id": ["exact", "in"],
            "project_id": ["exact", "in"],
            "site_id": ["exact", "in"],
            "campaign_id": ["exact", "in"],
            "platform_id": ["exact", "in"],
            "longitude": ["exact", "lt", "lte", "gt", "gte"],
            "latitude": ["exact", "lt", "lte", "gt", "gte"],
            "name": ["exact", "icontains"],
            "bathymetric_depth": ["exact", "lt", "lte", "gt", "gte"],
            "deployment_date": ["exact", "lt", "lte", "gt", "gte"],
            "deployment_vessel": ["exact", "icontains"],
            "recovery_date": ["exact", "lt", "lte", "gt", "gte"],
            "recovery_vessel": ["exact", "icontains"],
            "description": ["icontains"],
        }

    def resolve_responsible_parties(self: Deployment, info):
        return self.responsible_parties.all()

    display_name = graphene.String(required=True)

    @graphene_django_optimizer.resolver_hints()
    def resolve_display_name(self: Deployment, info) -> str:
        return self.__str__()
