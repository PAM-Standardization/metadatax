from django.db import models

from ._abstract_party import AbstractParty


class Individual(AbstractParty, models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Individual

    Adaptation:
        - name is declined in firstname/lastname and made required
        - position_name is moved in the relation between individual and organization
    """

    class Meta:
        db_table = "mx_common_individual"

    def __str__(self) -> str:
        return f"{self.firstname} {self.lastname.upper()}"

    firstname = models.CharField(
        max_length=255,
    )
    lastname = models.CharField(
        max_length=255,
    )
