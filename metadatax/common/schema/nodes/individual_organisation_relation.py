from django_extension.schema.types import ExtendedNode

from metadatax.common.models import IndividualOrganisationRelation


class IndividualOrganisationRelationNode(ExtendedNode):
    class Meta:
        model = IndividualOrganisationRelation
        fields = "__all__"
        filter_fields = {}
