import graphene
from django.db.models import QuerySet
from django_sidekit.schema.types import ExtendedNode

from metadatax.common.schema import PersonNode
from metadatax.data.models import VisualObservation, Behavior
from metadatax.ontology.schema import SourceNode, BehaviorNode


class VisualObservationNode(ExtendedNode):
    source = graphene.NonNull(SourceNode)
    observer = PersonNode()

    class Meta:
        model = VisualObservation
        fields = '__all__'
        filter_fields = {
        }

    behaviors = graphene.List(BehaviorNode)

    def resolve_behaviors(self: VisualObservation, info) -> QuerySet[Behavior]:
        print(self.behaviors.all())
        return self.behaviors.all()

    reactions_to_boat = graphene.List(BehaviorNode)

    def resolve_reactions_to_boat(self: VisualObservation, info) -> QuerySet[Behavior]:
        return self.reactions_to_boat.all()
