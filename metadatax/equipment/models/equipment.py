from django.db import models

from metadatax.utils import custom_fields
from metadatax.common.models import Responsibility
from .equipment_model import EquipmentModel


class Equipment(models.Model):
    """Equipment model"""

    class Meta:
        unique_together = ["model", "serial_number"]
        db_table = "mx_equipment_equipment"
        ordering = ("name", "model", "serial_number")

    def __str__(self):
        return f"{self.model} ({self.name or f"#{self.serial_number}"})"

    model = models.ForeignKey(EquipmentModel, related_name="equipments", on_delete=models.PROTECT)
    serial_number = models.CharField(
        max_length=100,
        help_text="Serial number of the equipment.",
    )

    owner = models.ForeignKey(
        to="common.Responsibility",
        on_delete=models.PROTECT,
        limit_choices_to={"role": Responsibility.Role.OWNER},
    )

    purchase_date = custom_fields.DateField(
        null=True,
        blank=True,
        help_text="Date of purchase.",
    )
    name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Name of the equipment.",
    )

    sensitivity = models.FloatField(
        null=True,
        blank=True,
        help_text="""
        Average sensitivity of the hydrophone (dB re 1V/µPa), pre-amplification included if applicable. 
        Sensitivity Sh of the hydrophone such that : data(uPa) = data(volt)*10^((-Sh-G)/20).
        See Recorder Gain for definition of G.
        Required only for hydrophones
        """,
    )
