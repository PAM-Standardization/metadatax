from django_extension.schema.types import ExtendedNode
import graphene
import graphene_django_optimizer

from metadatax.common.models import Individual
from .contact import ContactNode
from .individual_organisation_relation import IndividualOrganisationRelationNode


class IndividualNode(ExtendedNode):
    class Meta:
        model = Individual
        fields = "__all__"
        filter_fields = {}

    contact_info = graphene.List(ContactNode)

    @graphene_django_optimizer.resolver_hints()
    def resolve_contact_info(self: Individual, info):
        return self.contact_info.all()

    employers = graphene.List(
        IndividualOrganisationRelationNode,
        current=graphene.Boolean(),
    )

    @graphene_django_optimizer.resolver_hints()
    def resolve_employers(self: Individual, info, **kwargs):
        return self.employers.current(
            is_current=kwargs.pop('current')
        )
