"""Acquisition models for metadata app"""
from rest_framework import viewsets, mixins
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from metadatax.acquisition.models import Deployment
from metadatax.acquisition.serializers import DeploymentSerializer


class DeploymentViewSet(
    mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.ReadOnlyModelViewSet
):
    queryset = Deployment.objects.select_related(
        "campaign",
        "site",
        "platform",
        "platform__type",
    ).prefetch_related(
        "responsible_parties",
        "responsible_parties__individual",
        "responsible_parties__organisation",
    )
    serializer_class = DeploymentSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
    ]
    search_fields = [
        "name",
        "project__name",
        "project__accessibility",
        "site__name",
        "campaign__name",
        "platform__name",
        "platform__type__name",
        "deployment_vessel",
        "recovery_vessel",
        "responsible_parties__role",
        "responsible_parties__organisation__name",
        "responsible_parties__individual__firstname",
        "responsible_parties__individual__lastname",
    ]
