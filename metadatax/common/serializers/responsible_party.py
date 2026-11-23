from django_extension.serializers import EnumField
from rest_framework import serializers

from metadatax.common.models import ResponsibleParty, ResponsiblePartyParentRelation, ContactInfo, Address, \
    OnlineResource, Telephone


class OnlineResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnlineResource
        fields = "__all__"


class TelephoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Telephone
        fields = "__all__"

    kind = EnumField(enum=Telephone.Kind)


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = "__all__"


class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = "__all__"

    online_resources = OnlineResourceSerializer(many=True)
    phone_numbers = TelephoneSerializer(many=True)
    addresses = AddressSerializer(many=True)


class ResponsiblePartySerializer(serializers.ModelSerializer):
    class Meta:
        model = ResponsibleParty
        fields = "__all__"

    kind = EnumField(enum=ResponsibleParty.Kind)

    contact_info = ContactInfoSerializer()


class ResponsiblePartyParentRelationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResponsiblePartyParentRelation
        fields = "__all__"

    parent = ResponsiblePartySerializer()
    child = ResponsiblePartySerializer()
