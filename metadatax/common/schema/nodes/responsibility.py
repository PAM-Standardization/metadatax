from django_extension.schema.types import ExtendedNode
import graphene
import graphene_django_optimizer

from metadatax.common.models import Responsibility
from .individual import IndividualNode
from .organisation import OrganisationNode
from .party_union import PartyUnion
from ..enums import RoleEnum


class ResponsibilityNode(ExtendedNode):
    role = graphene.NonNull(RoleEnum)
    individual = IndividualNode()
    organisation = OrganisationNode()

    class Meta:
        model = Responsibility
        fields = "__all__"
        filter_fields = {
            'role': ('exact',),
            'individual': ('isnull',),
            'organisation': ('isnull',),
        }

    party = graphene.NonNull(PartyUnion)

    @graphene_django_optimizer.resolver_hints()
    def resolve_party(self: Responsibility, info):
        return self.party
