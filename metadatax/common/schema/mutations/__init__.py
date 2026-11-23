from graphene import ObjectType

from .contact import ContactMutation
from .responsible_party import ResponsiblePartyMutation


class CommonMutation(ObjectType):
    institution = InstitutionMutation.Field()
    team = TeamMutation.Field()
    create_person = CreatePerson.Field()

    contact = ContactMutation.Field()
    responsible_party = ResponsiblePartyMutation.Field()
