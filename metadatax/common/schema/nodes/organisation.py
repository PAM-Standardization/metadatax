from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.models import Organisation
from .contact import ContactNode


class OrganisationNode(ExtendedNode):
    contact_info = graphene.List(ContactNode)

    class Meta:
        model = Organisation
        fields = "__all__"
        filter_fields = {}

    def resolve_contact_info(self: Organisation, info):
        return self.contact_info.all()
