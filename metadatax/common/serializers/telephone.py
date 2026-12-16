from django_extension.serializers import EnumField
from rest_framework import serializers

from metadatax.common.models import Telephone


class TelephoneSerializer(serializers.ModelSerializer):
    number_type = EnumField(Telephone.NumberType)

    class Meta:
        model = Telephone
        fields = "__all__"
