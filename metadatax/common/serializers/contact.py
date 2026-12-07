from rest_framework import serializers

from metadatax.common.models import Contact
from .telephone import TelephoneSerializer
from .address import AddressSerializer
from .online_resource import OnlineResourceSerializer


class ContactSerializer(serializers.ModelSerializer):
    phone = TelephoneSerializer(many=True)
    address = AddressSerializer(many=True)
    online_resource = OnlineResourceSerializer(many=True)

    class Meta:
        model = Contact
        fields = "__all__"
