from django.contrib.postgres.fields import ArrayField
from django.db import models


class Address(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Address
    """

    class Meta:
        db_table = "mx_common_address"

    def __str__(self):
        return ", ".join(p for p in (self.city, self.country) if p) or f"Address #{self.pk}"

    contact = models.ForeignKey(
        to='common.Contact',
        on_delete=models.CASCADE,
        related_name="address"
    )

    delivery_point = ArrayField(
        models.CharField(),
        blank=True,
        null=True,
        help_text="Address line for the location. (eg:  street number and name, suite number, etc.)",
    )

    city = models.CharField(
        blank=True,
        null=True,
        help_text="City of the location."
    )

    administrative_area = models.CharField(
        blank=True,
        null=True,
        help_text="State, province of the location."
    )

    postal_code = models.CharField(
        blank=True,
        null=True,
        help_text="ZIP or other postal code"
    )

    country = models.CharField(
        blank=True,
        null=True,
        help_text="Country of the address."
    )

    electronic_mail_address = ArrayField(
        models.EmailField(),
        blank=True,
        null=True,
        help_text="Address of the electronic mailbox of the responsible organisation or individual."
    )
