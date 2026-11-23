from django.db import models

from metadatax.common.models import ResponsibleParty
from .bibliography import Bibliography


class Author(models.Model):
    class Meta:
        db_table = 'mx_bibliography_author'
        unique_together = (("order", "bibliography"),)
        ordering = ['order', 'person__name']

    def __str__(self):
        return f"{self.order} {self.person}"

    order = models.PositiveIntegerField(blank=True, null=True)
    bibliography = models.ForeignKey(
        to=Bibliography,
        on_delete=models.CASCADE,
        related_name="authors",
    )
    person = models.ForeignKey(
        ResponsibleParty,
        on_delete=models.CASCADE,
        related_name="authors",
        limit_choices_to={"kind": ResponsibleParty.Kind.PERSON},
    )
    organizations = models.ManyToManyField(
        ResponsibleParty,
        related_name="bibliography_authors",
        blank=True,
        limit_choices_to={"kind": ResponsibleParty.Kind.ORGANIZATION},
    )
