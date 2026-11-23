from django_extension.schema.fields import ByIdField
from graphene import ObjectType
from graphene_django_pagination import DjangoPaginationConnectionField

from .nodes import *


class CommonQuery(ObjectType):
    # ResponsibleParty
    all_responsible_parties = DjangoPaginationConnectionField(ResponsiblePartyNode)
    responsible_party_by_id = ByIdField(ResponsiblePartyNode)
