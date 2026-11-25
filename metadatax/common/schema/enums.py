from django_extension.schema.types import ExtendedEnumType

from metadatax.common.models import Role, Accessibility, ResponsibleParty, Telephone

__all__ = [
    'AccessibilityEnum',
    'RoleEnum',
    'ResponsiblePartyKindEnum',
    'TelephoneKindEnum',
]


class RoleEnum(ExtendedEnumType):
    class Meta:
        enum = Role

    MainContact = 'MC'
    Funder = 'F'
    ProjectOwner = 'PO'
    ProjectManager = 'PM'
    DatasetSupplier = 'DS'
    DatasetProducer = 'DP'
    ProductionDatabase = 'PD'
    ContactPoint = 'CP'


class AccessibilityEnum(ExtendedEnumType):
    class Meta:
        enum = Accessibility

    Confidential = 'C'
    UponRequest = 'R'
    OpenAccess = 'O'


class ResponsiblePartyKindEnum(ExtendedEnumType):
    class Meta:
        enum = ResponsibleParty.Kind

    Person = "person"
    Organization = "organization"


class TelephoneKindEnum(ExtendedEnumType):
    class Meta:
        enum = Telephone.Kind

    Voice = "voice"
    Facsimile = "facsimile"
