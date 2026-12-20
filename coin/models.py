
from django.db import models
from django.core.validators import MinValueValidator


class CoinPackage(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    qty = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    amount = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['amount']
        verbose_name = "Coin Package"
        verbose_name_plural = "Coin Packages"

    def __str__(self):
        return f"{self.name} - {self.qty} coins"
