from django.db import models


class OnlineResource(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_OnlineResource

    Adaptation:
        - Removed protocol (not used in ASA/ANSi)
        - Removed application_profile (not used in ASA/ANSi)
        - Removed application_profile (not used in ASA/ANSi)
        - Removed function (not used in ASA/ANSi)
        - Removed protocol_request (not used in ASA/ANSi)
    """

    class Meta:
        db_table = "mx_common_online_ressource"
        verbose_name = "online resource"

    def __str__(self):
        return self.name or self.linkage

    contact = models.ForeignKey(
        to='common.Contact',
        on_delete=models.CASCADE,
        related_name="online_resource"
    )

    linkage = models.URLField(
        max_length=2000,
        help_text="Location (address) for on-line access using a Uniform Resource Locator/ Uniform Resource Identifier "
                  "address or similar addressing scheme such as http://www.statkart.no/isotc211."
    )

    name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Name of online resource.",
    )

    description = models.TextField(
        blank=True,
        null=True,
        help_text="Detailed text description of what the online resource is/does.",
    )
