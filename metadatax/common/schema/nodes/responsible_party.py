from django_extension.schema.types import ExtendedNode
import graphene
from graphql import GraphQLResolveInfo

from metadatax.common.models import ResponsibleParty, ResponsiblePartyParentRelation, ContactInfo, OnlineResource, \
    Telephone, Address
from ..enums import ResponsiblePartyKindEnum, TelephoneKindEnum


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
    kind = graphene.NonNull(TelephoneKindEnum)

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
            "kind": ('exact',)
        }

    kind = graphene.NonNull(ResponsiblePartyKindEnum)

    parents = graphene.List(lambda: ResponsiblePartyNode)
    children = graphene.List(lambda: ResponsiblePartyNode)

    def resolve_parents(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return self.parents

    def resolve_children(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return self.children

    parent_relations = graphene.List(ResponsiblePartyParentRelationNode)
    children_relations = graphene.List(ResponsiblePartyParentRelationNode)

    def resolve_parent_relations(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return self.parent_relations.all()

    def resolve_children_relations(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return self.children_relations.all()

    current_parents = graphene.List(ResponsiblePartyParentRelationNode)
    current_children = graphene.List(ResponsiblePartyParentRelationNode)

    representation = graphene.NonNull(graphene.String)

    def resolve_representation(self: ResponsibleParty, info: GraphQLResolveInfo) -> str:
        return str(self)
