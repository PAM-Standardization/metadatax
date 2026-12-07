from django_extension.schema.types import ExtendedNode

from metadatax.bibliography.models import Author


class AuthorNode(ExtendedNode):
    class Meta:
        model = Author
        fields = "__all__"
        filter_fields = {
            "id": ["exact", "in"],
            "order": ["exact", "lt", "lte", "gt", "gte"],
            "bibliography_id": ["exact", "in"],
            "individual_id": ["exact", "in"],
        }
