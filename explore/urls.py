from django.urls import path, include
from .views import ExploreView

urlpatterns = [
    path('explore/', ExploreView.as_view(), name='explore'),
]
