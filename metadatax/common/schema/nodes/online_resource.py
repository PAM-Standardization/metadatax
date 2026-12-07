from django_extension.schema.types import ExtendedNode

from metadatax.common.models import OnlineResource


class OnlineResourceNode(ExtendedNode):
    class Meta:
        model = OnlineResource
        fields = "__all__"
        filter_fields = {}
