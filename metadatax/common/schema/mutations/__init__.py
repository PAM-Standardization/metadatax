from graphene import ObjectType

from .contact import ContactMutation
from .responsible_party import ResponsiblePartyMutation


class CommonMutation(ObjectType):
    contact = ContactMutation.Field()
    responsible_party = ResponsiblePartyMutation.Field()
