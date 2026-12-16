from django.db import models


class Responsibility(models.Model):
    """
    Based on the ISO 19115-1:2014/Amd.1:2018 specification - CI_Responsibility
    """

    class Role(models.TextChoices):
        """
        ISO 19115-1:2014/Amd.1:2018 specification - CI_RoleCode
        """
        RESOURCE_PROVIDER = ("RP", "Resource Provider")
        CUSTODIAN = ("Custodian", "Custodian")
        OWNER = ("Owner", "Owner")
        USER = ("User", "User")
        DISTRIBUTOR = ("Distrib", "Distributor")
        ORIGINATOR = ("Origin", "Originator")
        POINT_OF_CONTACT = ("PC", "Point of Contact")
        PRINCIPAL_INVESTIGATOR = ("PI", "Principal Investigator")
        PROCESSOR = ("Process", "Processor")
        PUBLISHER = ("Author", "Author")
        SPONSOR = ("Sponsor", "Sponsor")
        CO_AUTHOR = ("CA", "Co Author")
        COLLABORATOR = ("Collab", "Collaborator")
        EDITOR = ("Edit", "Editor")
        MEDIATOR = ("Med", "Mediator")
        RIGHTS_HOLDER = ("RH", "Rights Holder")
        CONTRIBUTOR = ("Contrib", "Contributor")
        FUNDER = ("Funder", "Funder")
        STAKEHOLDER = ("SH", "Stake holder")

    class Meta:
        db_table = "mx_common_responsibility"
        verbose_name_plural = 'Responsibilities'
        unique_together = ('role', 'individual', 'organisation')
        constraints = [
            models.CheckConstraint(
                name="responsibility__organisation_xor_individual",
                condition=models.Q(individual__isnull=False, organisation__isnull=True)
                          | models.Q(individual__isnull=True, organisation__isnull=False),
            )
        ]

    def __str__(self):
        return f"{self.Role(self.role).label}: {self.individual or self.organisation}"

    role = models.CharField(max_length=10, choices=Role.choices)

    individual = models.ForeignKey(
        to='common.Individual',
        on_delete=models.PROTECT,
        blank=True,
        null=True,
    )
    organisation = models.ForeignKey(
        to='common.Organisation',
        on_delete=models.PROTECT,
        blank=True,
        null=True,
    )

    @property
    def party(self):
        return self.individual or self.organisation
