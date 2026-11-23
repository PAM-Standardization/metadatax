from django.db import models

from .__enums__ import Role
from .responsible_party import ResponsibleParty


class ContactRelation(models.Model):
    class Meta:
        db_table = "mx_common_contactrelation"
        ordering = ("role",)

    def __str__(self):
        return f"{Role(self.role).label}: {self.contact}"

    role = models.CharField(max_length=2, choices=Role.choices)

    contact = models.ForeignKey(
        ResponsibleParty,
        on_delete=models.PROTECT,
    )
