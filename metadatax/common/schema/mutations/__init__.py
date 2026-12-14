from graphene import ObjectType

from .individual_organisation_relation import *
from .responsibility import *
from .address import *
from .telephone import *
from .online_resource import *
from .contact import *
from .individual import *
from .organisation import *


class CommonMutation(ObjectType):
    # Responsibility
    create_responsibility = CreateResponsibilityMutation.Field()

    # Individual
    create_individual = CreateIndividualMutation.Field()
    update_individual = UpdateIndividualMutation.Field()
    delete_individual = DeleteIndividualMutation.Field()

    # Organisation
    create_organisation = CreateOrganisationMutation.Field()
    update_organisation = UpdateOrganisationMutation.Field()
    delete_organisation = DeleteOrganisationMutation.Field()

    # IndividualOrganisationRelation
    create_individual_organisation_relation = CreateIndividualOrganisationRelationMutation.Field()
    update_individual_organisation_relation = UpdateIndividualOrganisationRelationMutation.Field()
    delete_individual_organisation_relation = DeleteIndividualOrganisationRelationMutation.Field()

    # (Individual|Organisation).Contact
    create_contact = CreateContactMutation.Field()
    update_contact = UpdateContactMutation.Field()
    delete_contact = DeleteContactMutation.Field()

    # ResponsibleParty.ContactInfo.Address
    create_address = CreateAddressMutation.Field()
    update_address = UpdateAddressMutation.Field()
    delete_address = DeleteAddressMutation.Field()

    # ResponsibleParty.ContactInfo.Telephone
    create_telephone = CreateTelephoneMutation.Field()
    update_telephone = UpdateTelephoneMutation.Field()
    delete_telephone = DeleteTelephoneMutation.Field()

    # ResponsibleParty.ContactInfo.OnlineResource
    create_online_resource = CreateOnlineResourceMutation.Field()
    update_online_resource = UpdateOnlineResourceMutation.Field()
    delete_online_resource = DeleteOnlineResourceMutation.Field()
