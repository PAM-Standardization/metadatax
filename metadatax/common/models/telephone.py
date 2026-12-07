from django.db import models


class Telephone(models.Model):
    """
    ISO 19115-1:2014/Amd.1:2018 specification - CI_Telephone
    """

    class NumberType(models.TextChoices):
        VOICE = "voice", "Voice"
        FACSIMILE = "facsimile", "Fax"
        SMS = "sms", "SMS"

    class Meta:
        db_table = "mx_common_telephone"
        unique_together = ("number", "number_type")

    def __str__(self):
        if self.number_type:
            return f"{self.number_type}: {self.number}"
        return self.number

    contact = models.ForeignKey(
        to='common.Contact',
        on_delete=models.CASCADE,
        related_name="phone"
    )

    number = models.CharField(
        max_length=255,
        help_text="Telephone number by which individuals can contact responsible organisation or individual."
    )

    number_type = models.CharField(
        max_length=9,
        choices=NumberType.choices,
        blank=True,
        null=True,
        help_text="Type of telephone number."
    )
