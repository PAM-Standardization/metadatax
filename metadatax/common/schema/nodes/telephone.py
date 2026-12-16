from django_extension.schema.types import ExtendedNode

from metadatax.common.models import Telephone
from ..enums import NumberTypeEnum


class TelephoneNode(ExtendedNode):
    number_type = NumberTypeEnum()

    class Meta:
        model = Telephone
        fields = "__all__"
        filter_fields = {}
