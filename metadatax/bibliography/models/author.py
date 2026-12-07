from django.db import models

from .bibliography import Bibliography


class Author(models.Model):
    class Meta:
        db_table = 'mx_bibliography_author'
        unique_together = (("order", "bibliography"),)
        ordering = ['order', 'individual__lastname']

    def __str__(self):
        return f"{self.order} {self.individual}"

    order = models.PositiveIntegerField(blank=True, null=True)
    bibliography = models.ForeignKey(
        to=Bibliography,
        on_delete=models.CASCADE,
        related_name="authors",
    )
    individual = models.ForeignKey(
        to="common.Individual",
        on_delete=models.CASCADE,
    )
    organisations = models.ManyToManyField(
        to="common.Organisation",
        blank=True,
    )
