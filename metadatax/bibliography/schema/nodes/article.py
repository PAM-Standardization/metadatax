from django.db.models import QuerySet
import graphene
from django_extension.schema.types import ExtendedNode
from graphql import GraphQLResolveInfo

from metadatax.bibliography.models import Article
from metadatax.bibliography.schema import BibliographyTypeEnum
from metadatax.bibliography.schema.enums import BibliographyStatusEnum
from metadatax.common.schema.nodes.tag import TagNode
from .author import AuthorNode


class ArticleNode(ExtendedNode):
    type = graphene.NonNull(BibliographyTypeEnum)
    status = graphene.NonNull(BibliographyStatusEnum)

    tags = graphene.List(TagNode)
    authors = graphene.List(AuthorNode)

    journal = graphene.String(required=True)

    class Meta:
        model = Article
        exclude = (
            "conference_name",
            "conference_location",
            "conference_abstract_book_url",
            "poster_url",
            "publication_place",
            "repository_url",
        )
        filter_fields = {
            "id": ["exact", "in"],
            "type": ["exact", "in"],
            "title": ["exact", "icontains"],
            "journal": ["exact", "icontains"],
            "doi": ["exact"],
            "status": ["exact"],
            "publication_date": ["exact", "lt", "lte", "gt", "gte"],
        }

    def resolve_authors(self: Article, info: GraphQLResolveInfo) -> QuerySet:
        return self.authors.all()
