from django.db.models import QuerySet, Exists
from django.db.models.expressions import OuterRef
from django_extension.filters import IDFilter
from django_extension.schema.types import ExtendedNode
from django_filters import FilterSet, CharFilter
import graphene
import graphene_django_optimizer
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
    telephones = graphene.List(TelephoneNode)
    addresses = graphene.List(AddressNode)

    class Meta:
        model = ContactInfo

    @graphene_django_optimizer.resolver_hints()
    def resolve_online_resources(self: ContactInfo, info) -> QuerySet[OnlineResource]:
        return self.online_resources.all()

    @graphene_django_optimizer.resolver_hints()
    def resolve_telephones(self: ContactInfo, info) -> QuerySet[Telephone]:
        return self.telephones.all()

    @graphene_django_optimizer.resolver_hints()
    def resolve_addresses(self: ContactInfo, info) -> QuerySet[Address]:
        return self.addresses.all()


class ResponsiblePartyFilterSet(FilterSet):
    current_parent_relations__parent__name = CharFilter(
        method="current_parent_name_search",
    )
    current_parent_relations__parent_id = IDFilter(
        method="current_parent_id_search",
    )

    class Meta:
        model = ResponsibleParty
        fields = {
            "kind": ('exact',),
            "name": ('icontains',),
        }

    def current_parent_name_search(self, queryset: QuerySet[ResponsibleParty], _, value) -> QuerySet[ResponsibleParty]:
        return queryset.filter(
            Exists(
                ResponsiblePartyParentRelation.objects.filter(
                    child_id=OuterRef('pk'),
                    parent__name__icontains=value
                ).current().distinct()
            )
        )

    def current_parent_id_search(self, queryset: QuerySet[ResponsibleParty], _, value) -> QuerySet[ResponsibleParty]:
        return queryset.filter(
            Exists(
                ResponsiblePartyParentRelation.objects.filter(
                    child_id=OuterRef('pk'),
                    parent_id=value
                ).current().distinct()
            )
        )


class ResponsiblePartyNode(ExtendedNode):
    class Meta:
        model = ResponsibleParty
        fields = "__all__"
        filterset_class = ResponsiblePartyFilterSet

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
