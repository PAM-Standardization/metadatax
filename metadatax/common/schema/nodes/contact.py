from django_extension.schema.types import ExtendedNode
import graphene

from metadatax.common.models import Contact
from .address import AddressNode
from .telephone import TelephoneNode
from .online_resource import OnlineResourceNode


class ContactNode(ExtendedNode):
    address = graphene.List(AddressNode)
    phone = graphene.List(TelephoneNode)
    online_resource = graphene.List(OnlineResourceNode)

    class Meta:
        model = Contact
        fields = "__all__"
        filter_fields = {}

    def resolve_telephone(self: Contact, info):
        return self.phone.all()

    def resolve_address(self: Contact, info):
        return self.address.all()

    def resolve_online_resource(self: Contact, info):
        return self.online_resource.all()
