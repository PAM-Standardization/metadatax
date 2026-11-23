from django_extension.schema.types import ExtendedNode
import graphene
from graphql import GraphQLResolveInfo

from metadatax.common.models import ResponsibleParty, ResponsiblePartyParentRelation, ContactInfo, OnlineResource, \
    Telephone, Address


class ResponsiblePartyParentRelationNode(ExtendedNode):
    class Meta:
        model = ResponsiblePartyParentRelation


class OnlineResourceNode(ExtendedNode):
    class Meta:
        model = OnlineResource


class AddressNode(ExtendedNode):
    class Meta:
        model = Address


class TelephoneNode(ExtendedNode):
    class Meta:
        model = Telephone


class ContactInfoNode(ExtendedNode):
    online_resources = graphene.List(OnlineResourceNode)
    phone_numbers = graphene.List(TelephoneNode)
    addresses = graphene.List(AddressNode)

    class Meta:
        model = ContactInfo


class ResponsiblePartyNode(ExtendedNode):
    class Meta:
        model = ResponsibleParty
        fields = "__all__"
        filter_fields = {
        }

    current_parents = graphene.List(ResponsiblePartyParentRelationNode)

    representation = graphene.NonNull(graphene.String)

    def resolve_representation(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return str(self)
