from graphene import ObjectType

from .address import CreateAddressMutation, UpdateAddressMutation, DeleteAddressMutation
from .telephone import CreateTelephoneMutation, UpdateTelephoneMutation, DeleteTelephoneMutation
from .online_resource import CreateOnlineResourceMutation, UpdateOnlineResourceMutation, DeleteOnlineResourceMutation
from .contact import ContactMutation
from .contact_info import ContactInfoMutation
from .responsible_party import CreateResponsiblePartyMutation, UpdateResponsiblePartyMutation, \
    DeleteResponsiblePartyMutation
from .responsible_party_parent import CreateResponsiblePartyParentMutation, UpdateResponsiblePartyParentMutation, \
    DeleteResponsiblePartyParentMutation


class CommonMutation(ObjectType):
    contact = ContactMutation.Field()

    # ResponsibleParty
    create_responsible_party = CreateResponsiblePartyMutation.Field()
    update_responsible_party = UpdateResponsiblePartyMutation.Field()
    delete_responsible_party = DeleteResponsiblePartyMutation.Field()

    # ResponsibleParty.parents
    add_responsible_party_parent = CreateResponsiblePartyParentMutation.Field()
    update_responsible_party_parent = UpdateResponsiblePartyParentMutation.Field()
    delete_responsible_party_parent = DeleteResponsiblePartyParentMutation.Field()

    # ResponsibleParty.ContactInfo
    update_responsible_party_contact_info = ContactInfoMutation.Field()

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
