from django_extension.schema.types import ExtendedEnumType

from metadatax.common.models import Accessibility, Responsibility, Telephone

__all__ = [
    'AccessibilityEnum',
    'RoleEnum',
    'NumberTypeEnum',
]


class RoleEnum(ExtendedEnumType):
    class Meta:
        enum = Responsibility.Role

    ResourceProvider = "RP"
    Custodian = "Custodian"
    Owner = "Owner"
    User = "User"
    Distributor = "Distrib"
    Originator = "Origin"
    PointOfContact = "PC"
    PrincipalInvestigator = "PI"
    Processor = "Process"
    Author = "Author"
    Sponsor = "Sponsor"
    CoAuthor = "CA"
    Collaborator = "Collab"
    Editor = "Edit"
    Mediator = "Med"
    RightsHolder = "RH"
    Contributor = "Contrib"
    Funder = "Funder"
    Stakeholder = "SH"


class AccessibilityEnum(ExtendedEnumType):
    class Meta:
        enum = Accessibility

    Confidential = 'C'
    UponRequest = 'R'
    OpenAccess = 'O'


class NumberTypeEnum(ExtendedEnumType):
    class Meta:
        enum = Telephone.NumberType

    Voice = "voice"
    Fax = "facsimile"
    SMS = "sms"
