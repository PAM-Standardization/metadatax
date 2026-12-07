from django.db import models


class Contact(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Contact
    """

    class Meta:
        db_table = "mx_common_contact"

    # TODO:
    #   - __str__

    hours_of_service = models.TextField(
        blank=True,
        null=True,
        help_text="Supplemental instructions on how or when to contact the individual or organisation",
    )

    contact_type = models.TextField(
        blank=True,
        null=True,
        help_text="Type of the contact. (eg: technical support or helpdesk, public relations, administrative...)",
    )
