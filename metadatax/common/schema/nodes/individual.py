from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.models import Individual
from .contact import ContactNode


class IndividualNode(ExtendedNode):
    contact_info = graphene.List(ContactNode)

    class Meta:
        model = Individual
        fields = "__all__"
        filter_fields = {}

    def resolve_contact_info(self: Individual, info):
        return self.contact_info.all()
