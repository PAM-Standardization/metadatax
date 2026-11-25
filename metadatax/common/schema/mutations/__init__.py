from graphene import ObjectType

from .address import CreateAddressMutation, UpdateAddressMutation, DeleteAddressMutation
from .telephone import CreateTelephoneMutation, UpdateTelephoneMutation, DeleteTelephoneMutation
from .online_resource import CreateOnlineResourceMutation, UpdateOnlineResourceMutation, DeleteOnlineResourceMutation
from .contact import ContactMutation
from .responsible_party import CreateResponsiblePartyMutation


class CommonMutation(ObjectType):
    create_responsible_party = CreateResponsiblePartyMutation.Field()

    contact = ContactMutation.Field()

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
