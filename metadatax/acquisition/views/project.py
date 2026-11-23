from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from metadatax.acquisition.models import Project
from metadatax.acquisition.serializers import ProjectSerializer


class ProjectViewSet(
    mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.ReadOnlyModelViewSet
):
    queryset = Project.objects.select_related("project_type", ).prefetch_related(
        "contacts",
        "contacts__contact",
        "contacts__contact__parents",
    )
    serializer_class = ProjectSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
    ]
    search_fields = [
        "name",
        "contacts__role",
        "contacts__contact__name",
        "contacts__contact__parents__name",
        "accessibility",
        "doi",
        "project_type__name",
        "project_goal",
        "financing",
    ]
