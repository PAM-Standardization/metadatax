from django_extension.schema.fields import ByIdField
from graphene import ObjectType
from graphene_django_pagination import DjangoPaginationConnectionField

from .nodes import *


class CommonQuery(ObjectType):
    # Responsibility
    all_responsibilities = DjangoPaginationConnectionField(ResponsibilityNode)

    # Individuals
    all_individuals = DjangoPaginationConnectionField(IndividualNode)
    individual_by_id = ByIdField(IndividualNode)

    # Organisations
    all_organisations = DjangoPaginationConnectionField(OrganisationNode)
    organisation_by_id = ByIdField(OrganisationNode)
