from django_extension.schema.types import ExtendedNode
import graphene
import graphene_django_optimizer

from metadatax.common.models import Organisation
from .contact import ContactNode
from .individual_organisation_relation import IndividualOrganisationRelationNode


class OrganisationNode(ExtendedNode):
    class Meta:
        model = Organisation
        fields = "__all__"
        filter_fields = {}

    contact_info = graphene.List(ContactNode)

    @graphene_django_optimizer.resolver_hints()
    def resolve_contact_info(self: Organisation, info):
        return self.contact_info.all()

    employees = graphene.List(
        IndividualOrganisationRelationNode,
        current=graphene.Boolean(),
    )

    @graphene_django_optimizer.resolver_hints()
    def resolve_employees(self: Organisation, info, **kwargs):
        return self.employees.current(
            is_current=kwargs.pop('current')
        )
