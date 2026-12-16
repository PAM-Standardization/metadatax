from django_extension.schema.types import ExtendedNode

from metadatax.common.models import Address


class AddressNode(ExtendedNode):
    class Meta:
        model = Address
        fields = "__all__"
        filter_fields = {}
