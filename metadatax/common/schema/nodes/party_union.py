import graphene

from .individual import IndividualNode
from .organisation import OrganisationNode

__all__ = [
    'PartyUnion',
]


class PartyUnion(graphene.types.Union):
    class Meta:
        types = [
            IndividualNode,
            OrganisationNode,
        ]
        filter_fields = {
            "id": ["exact", "in"],
            "type": ["exact", "in"],
            "title": ["exact", "icontains"],
            "doi": ["exact"],
            "status": ["exact"],
            "publication_date": ["exact", "lt", "lte", "gt", "gte"],
        }
