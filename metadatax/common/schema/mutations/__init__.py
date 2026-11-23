from graphene import ObjectType

from .contact import ContactMutation
from .responsible_party import CreateResponsiblePartyMutation


class CommonMutation(ObjectType):
    create_responsible_party = CreateResponsiblePartyMutation.Field()

    contact = ContactMutation.Field()
