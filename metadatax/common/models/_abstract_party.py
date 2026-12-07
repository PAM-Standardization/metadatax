from django.db import models


class AbstractParty(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Party

    Adaptation:
        - name is not defined here as it is declined in firstname/lastname for individual and required for organizations
    """

    class Meta:
        abstract = True

    contact_info = models.ManyToManyField(
        to='common.Contact',
        blank=True
    )
