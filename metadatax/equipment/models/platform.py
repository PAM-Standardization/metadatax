from django.db import models

from .platform_type import PlatformType


class Platform(models.Model):
    """Platform model"""

    class Meta:
        unique_together = ["type", "name"]
        db_table = "mx_equipment_platform"

    def __str__(self):
        if self.name:
            return f"{self.name} ({self.type})"
        return str(self.type)

    responsible_parties = models.ManyToManyField(
        to='common.Responsibility',
        blank=True,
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
