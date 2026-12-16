from django.db.models import QuerySet
from django_extension.schema.types import ExtendedNode
from django_filters import FilterSet, BooleanFilter

from metadatax.common.models import IndividualOrganisationRelation, IndividualOrganisationRelationQuerySet


class IndividualOrganisationRelationFilterSet(FilterSet):
    current = BooleanFilter(method="filter_current")

    class Meta:
        model = IndividualOrganisationRelation
        fields = {}

    def filter_current(self, queryset: QuerySet[IndividualOrganisationRelation], name, value):
        if value:
            return queryset.filter(IndividualOrganisationRelationQuerySet.current_filter())

        return queryset.filter(~IndividualOrganisationRelationQuerySet.current_filter())


class IndividualOrganisationRelationNode(ExtendedNode):
    class Meta:
        model = IndividualOrganisationRelation
        fields = "__all__"
        filterset_class = IndividualOrganisationRelationFilterSet
