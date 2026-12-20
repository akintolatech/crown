from django.shortcuts import render
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated

from .models import CoinPackage
from .serializers import CoinPackageSerializer


class CoinPackageListView(ListAPIView):

    serializer_class = CoinPackageSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CoinPackage.objects.filter(
            is_active=True
        ).order_by('amount')