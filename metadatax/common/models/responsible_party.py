import datetime
from typing import Optional

from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.db.models import QuerySet, Q


class ResponsibleParty(models.Model):
    """
    Based on the ISO 19115 specification - Responsible Party

    Adaptations:
        - add a "kind" property
        - replace individual_name | organization_name by name
        - replace position_name by position
        - add a parent
    """

    class Kind(models.TextChoices):
        PERSON = "person", "Person"
        ORGANIZATION = "organization", "Organization"

    class Meta:
        db_table = "mx_common_responsibleparty"
        verbose_name_plural = "responsible parties"
        ordering = ("name", "id",)

    def __str__(self):
        if self.current_parents.count() > 0:
            return f"{self.name} ({", ".join([str(p.parent) for p in self.current_parents.all()])})"
        return self.name

    kind = models.CharField(
        max_length=12,
        choices=Kind.choices,
        help_text="Kind of responsible party (person | organization)"
    )

    external_id = models.CharField(
        blank=True,
        null=True,
        help_text="A handle to an external database. "
                  "This is useful for exposing data publicly in settings "
                  "where privacy concerns prevent the release of individuals’ names."
    )

    name = models.CharField(
        help_text="Responsible party’s name. "
                  "When there are privacy concerns, a uniform resource identifier (URI) "
                  "may be used in place of the person’s name."
    )

    position = models.CharField(
        blank=True,
        null=True,
        help_text="Role or title of the responsible party."
    )

    contact_info = models.OneToOneField(
        "ContactInfo",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="responsible_party",
        help_text="A set of contact information"
    )

    @property
    def parents(self) -> QuerySet["ResponsibleParty"]:
        return ResponsibleParty.objects.filter(id__in=self.parent_relations.values_list('parent_id', flat=True))

    @property
    def children(self) -> QuerySet["ResponsibleParty"]:
        return ResponsibleParty.objects.filter(id__in=self.children_relations.values_list('child_id', flat=True))

    @property
    def individual_name(self) -> Optional[str]:
        if self.kind == self.Kind.PERSON:
            return self.name
        return None

    @property
    def organization_name(self) -> Optional[str]:
        if self.kind == self.Kind.ORGANIZATION:
            return self.name
        if self.parents.count() > 0:
            return ', '.join(self.parents.values_list('name', flat=True))
        return None

    @property
    def position_name(self) -> Optional[str]:
        return self.position

    @property
    def current_parents(self) -> QuerySet["ResponsiblePartyParentRelation"]:
        return (
            self.parent_relations
            .filter(
                (Q(from_date__lte=datetime.date.today()) | Q(from_date__isnull=True))
                & (Q(to_date__gte=datetime.date.today()) | Q(to_date__isnull=True))
            )
            .distinct()
        )

    @property
    def current_children(self) -> QuerySet["ResponsiblePartyParentRelation"]:
        return (
            self.children_relations
            .filter(
                (Q(from_date__lte=datetime.date.today()) | Q(from_date__isnull=True))
                & (Q(to_date__gte=datetime.date.today()) | Q(to_date__isnull=True))
            )
            .distinct()
        )

    def get_or_create_contact_info(self) -> 'ContactInfo':
        if not self.contact_info:
            self.contact_info = ContactInfo.objects.create()
            self.save()
        return self.contact_info


class ResponsiblePartyParentRelation(models.Model):
    class Meta:
        db_table = "mx_common_responsiblepartyparentrelation"

    parent = models.ForeignKey(
        ResponsibleParty,
        related_name='children_relations',
        on_delete=models.CASCADE,
    )
    child = models.ForeignKey(
        ResponsibleParty,
        related_name='parent_relations',
        on_delete=models.CASCADE,
    )
    from_date = models.DateField(blank=True, null=True)
    to_date = models.DateField(blank=True, null=True)


class ContactInfo(models.Model):
    """
    ASA/ANSI S3/SC1.7-2026
    Based on the ISO 19115 - Contact

    Adaptations:
        - online resources can be multiples
    """

    class Meta:
        db_table = "mx_common_contactinfo"
        verbose_name_plural = "contact info"

    def __str__(self):
        return f"ContactInfo: {self.responsible_party}"

    hours_of_service = models.CharField(
        blank=True,
        null=True,
        help_text="Information on when responsibleParty can be reached."
    )

    contact_instructions = models.TextField(
        blank=True,
        null=True,
        help_text="Information about contacting the person or organization detailed in the fields above."
    )


class OnlineResource(models.Model):
    """
    Based on the ISO 19115 - CI_OnlineResource
    """

    class Meta:
        db_table = "mx_common_onlineressource"
        verbose_name = "online resource"

    def __str__(self):
        return self.name or self.linkage

    contact_info = models.ForeignKey(
        ContactInfo,
        on_delete=models.CASCADE,
        related_name="online_resources"
    )

    linkage = models.URLField(max_length=2000)
    name = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)


class Telephone(models.Model):
    """
    Based on the ISO 19115 - Telephone
    """

    class Kind(models.TextChoices):
        VOICE = "voice", "Voice"
        FACSIMILE = "facsimile", "Facsimile"

    class Meta:
        db_table = "mx_common_telephone"

    def __str__(self):
        return f"{self.kind}: {self.number}"

    contact_info = models.ForeignKey(
        ContactInfo,
        on_delete=models.CASCADE,
        related_name="telephones"
    )
    kind = models.CharField(max_length=9, choices=Kind.choices)
    number = models.CharField(
        max_length=255,
        help_text="Textual representation of a telephone number, e.g., +1 555-589-2983."
    )


class Address(models.Model):
    """
    Based on the ISO 19115 - Address
    """

    class Meta:
        db_table = "mx_common_address"

    def __str__(self):
        return ", ".join(p for p in (self.city, self.country) if p) or f"Address #{self.pk}"

    contact_info = models.ForeignKey(
        ContactInfo,
        on_delete=models.CASCADE,
        related_name="addresses"
    )

    delivery_point = models.CharField(
        blank=True,
        null=True,
        help_text="street, PO box...",
    )

    city = models.CharField(
        blank=True,
        null=True,
        help_text="Delivery city."
    )

    administrative_area = models.CharField(
        blank=True,
        null=True,
        help_text="Delivery area, such as state, department, or province."
    )

    postal_code = models.CharField(
        blank=True,
        null=True,
        help_text="Postal service delivery aid, "
                  "e.g., United States zip code, French code postal, Mexican código postal, etc."
    )

    country = models.CharField(
        blank=True,
        null=True,
        help_text="Delivery country."
    )

    electronic_mail_address = ArrayField(
        models.EmailField(),
        blank=True,
        null=True,
    )
