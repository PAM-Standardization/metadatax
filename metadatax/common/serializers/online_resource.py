from rest_framework import serializers

from metadatax.common.models import OnlineResource


class OnlineResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnlineResource
        fields = "__all__"
