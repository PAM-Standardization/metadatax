from django.db import models

from metadatax.common.models import ResponsibleParty
from .platform_type import PlatformType


class Platform(models.Model):
    """Platform model"""

    class Meta:
        unique_together = ["owner", "provider", "type", "name"]
        db_table = "mx_equipment_platform"

    def __str__(self):
        if self.name:
            return self.name
        return f"{self.type} (owner: {self.owner} ; provider: {self.provider})"

    owner = models.ForeignKey(
        ResponsibleParty, on_delete=models.PROTECT, related_name="owned_platforms",
        blank=True, null=True
    )
    provider = models.ForeignKey(
        ResponsibleParty, on_delete=models.PROTECT, related_name="provided_platforms",
        blank=True, null=True
    )
    type = models.ForeignKey(
        PlatformType, on_delete=models.PROTECT, related_name="platforms"
    )

    name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Name of the platform",
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Description of the platform",
    )
