from rest_framework import serializers
from ..models import Operator, Station, ChargingPort


class OperatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Operator
        fields = ("name", "logo")


class StationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Station
        fields = "__all__"
        extra_kwargs = {
            "operator": {"write_only": True}
        }

    def to_representation(self, instance):
        repr_ = super().to_representation(instance)
        repr_["operator"] = OperatorSerializer(instance.operator).data
        return repr_


class ChargingPortSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChargingPort
        fields = "__all__"
