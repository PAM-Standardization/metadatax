import datetime

from django.db import models
from django.db.models import Q
from django_extension.models import ExtendedQuerySet


class IndividualOrganisationRelationQuerySet(ExtendedQuerySet):
    def current(self):
        return self.filter(
            (Q(from_date__lte=datetime.date.today()) | Q(from_date__isnull=True))
            & (Q(to_date__gte=datetime.date.today()) | Q(to_date__isnull=True))
        )


class IndividualOrganisationRelation(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Individual <> CI_Organisation

    Adaptation:
        - position_name comes from CI_Individual
        - added team_name
    """
    objects = models.Manager.from_queryset(IndividualOrganisationRelationQuerySet)()

    class Meta:
        db_table = "mx_common_individual_organisation_relation"

    def __str__(self) -> str:
        return f"{self.organisation} <> {self.individual}"

    individual = models.ForeignKey(
        to="common.Individual",
        on_delete=models.PROTECT,
        related_name="employers"
    )
    organisation = models.ForeignKey(
        to="common.Organisation",
        on_delete=models.PROTECT,
        related_name="employees"
    )

    from_date = models.DateField(blank=True, null=True)

    to_date = models.DateField(blank=True, null=True)

    position_name = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text="Position of the individual in the organisation.",
    )

    team_name = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text="Team of the individual in the organisation.",
    )
