from django_extension.schema.fields import ByIdField
from graphene import ObjectType
from graphene_django_pagination import DjangoPaginationConnectionField

from .nodes import *


class CommonQuery(ObjectType):
    # Person
    all_persons = DjangoPaginationConnectionField(PersonNode)
    person_by_id = ByIdField(PersonNode)

    # Team
    all_teams = DjangoPaginationConnectionField(TeamNode)
    team_by_id = ByIdField(TeamNode)

    # Institution
    all_institutions = DjangoPaginationConnectionField(InstitutionNode)
    institution_by_id = ByIdField(InstitutionNode)

    # ResponsibleParty
    all_responsible_parties = DjangoPaginationConnectionField(ResponsiblePartyNode)
    responsible_party_by_id = ByIdField(ResponsiblePartyNode)
