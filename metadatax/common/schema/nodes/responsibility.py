from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.models import Responsibility
from .individual import IndividualNode
from .organisation import OrganisationNode
from ..enums import RoleEnum


class ResponsibilityNode(ExtendedNode):
    role = graphene.NonNull(RoleEnum)
    individual = IndividualNode()
    organisation = OrganisationNode()

    class Meta:
        model = Responsibility
        fields = "__all__"
        filter_fields = {}
