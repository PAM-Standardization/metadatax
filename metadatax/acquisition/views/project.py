from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from metadatax.acquisition.models import Project
from metadatax.acquisition.serializers import ProjectSerializer


class ProjectViewSet(
    mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.ReadOnlyModelViewSet
):
    queryset = Project.objects.select_related("project_type", ).prefetch_related(
        "responsible_parties",
        "responsible_parties__individual",
        "responsible_parties__organisation",
    )
    serializer_class = ProjectSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
    ]
    search_fields = [
        "name",
        "responsible_parties__role",
        "responsible_parties__organisation__name",
        "responsible_parties__individual__firstname",
        "responsible_parties__individual__lastname",
        "accessibility",
        "doi",
        "project_type__name",
        "project_goal",
        "financing",
    ]
