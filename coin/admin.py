from django.contrib import admin
from .models import CoinPackage


@admin.register(CoinPackage)
class CoinPackageAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'qty',
        'amount',
        'is_active',
        'created_at',
    )

    list_filter = ('is_active',)

    search_fields = ('name',)

    list_editable = ('is_active',)

    ordering = ('amount',)