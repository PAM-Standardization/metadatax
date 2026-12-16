from django.db import models

from ._abstract_party import AbstractParty


class Organisation(AbstractParty, models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Organisation

    Adaptation:
        - name is required
        - logo is not used
    """

    class Meta:
        db_table = "mx_common_organisation"

    def __str__(self) -> str:
        return self.name

    name = models.CharField(max_length=255)
