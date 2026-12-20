from django.urls import path, include
from .views import CoinPackageListView


urlpatterns = [
    path(
        'packages/',
        CoinPackageListView.as_view(),
        name='coin-packages'
    ),
]