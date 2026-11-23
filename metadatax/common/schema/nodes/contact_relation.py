from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.models import ContactRelation
from .responsible_party import ResponsiblePartyNode
from ..enums import RoleEnum


class ContactRelationNode(ExtendedNode):
    role = graphene.NonNull(RoleEnum)
    contact = graphene.NonNull(ResponsiblePartyNode)

    class Meta:
        model = ContactRelation
        fields = "__all__"
        filter_fields = {}
