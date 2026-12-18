from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from account.models import Profile
from .serializers import ExploreProfileSerializer

# Create your views here.
class ExploreView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Profile.objects.select_related('user').all()
    serializer_class = ExploreProfileSerializer
