from rest_framework import serializers
from .models import CoinPackage


class CoinPackageSerializer(serializers.ModelSerializer):

    class Meta:
        model = CoinPackage

        fields = [
            'id',
            'name',
            'qty',
            'amount',
        ]