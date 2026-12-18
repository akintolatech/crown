import random
from datetime import timedelta
from decimal import Decimal
from django.utils import timezone

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

from django.db.models.signals import post_save
from django.dispatch import receiver



class User(AbstractUser):
    email = models.EmailField(unique=True)


class ActiveProfileManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(account_status=Profile.AccountStatus.ACTIVE)


class Rank(models.Model):
    name = models.CharField(max_length=50)
    level = models.IntegerField(default=1)
    image = models.ImageField(upload_to="ranks/", null=True, blank=True)

    def __str__(self):
        return self.name


class Profile(models.Model):

    class AccountStatus(models.TextChoices):
        DORMANT = "DM", "Dormant"
        ACTIVE = "AC", "Active"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    rank = models.ForeignKey(Rank, on_delete=models.PROTECT, )
    gems = models.IntegerField(default=0)
    coins = models.IntegerField(default=0)

    account_status = models.CharField(
        max_length=2,
        choices=AccountStatus.choices,
        default=AccountStatus.DORMANT
    )

    photo = models.ImageField(
        upload_to='photos',
        blank=True,
        null=True
    )

    phone_number = models.CharField(max_length=11, null=True, blank=True)
    gold_plan_active = models.BooleanField(default=False)
    total_sent_transfers = models.IntegerField(default=0)
    whatsapp_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_whatsapp_withdrawal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    deposit_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    earning_balance = models.DecimalField(max_digits=100, decimal_places=2, default=Decimal("0.00"))
    # earning_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    referral_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    amount_withdrawn = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='invited_users',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    referral_link = models.URLField(
        max_length=255,
        blank=True,
        null=True
    )  # Store the referral link

    objects = models.Manager()  # Default manager
    active_profiles = ActiveProfileManager()  # Custom manager for active profiles

    # def get_referral_link(self):
    #     # Get the first domain from ALLOWED_HOSTS (ensure it's a valid domain)
    #     if settings.ALLOWED_HOSTS:
    #         domain = settings.ALLOWED_HOSTS[0]
    #         return f"https://{domain}/account/register/?invitedby={self.user.username}"
    #     return None


    # def get_referral_link(self):
    #     return f"http://127.0.0.1:8000/account/register/?invitedby={self.user.username}"

    # def get_referral_link(self, request: HttpRequest):
    #     site = get_current_site(request)  # Gets the domain dynamically
    #     return f"http://{site.domain}/account/register/?invitedby={self.user.username}"
    #
    # def user_referrals(self):
    #     return Profile.objects.filter(invited_by=self.user)
    #
    # def referrals_count(self):
    #     return Profile.objects.filter(invited_by=self.user).count()
    #
    # def active_referrals_count(self):
    #     """Returns the count of active referrals."""
    #     return Profile.objects.filter(invited_by=self.user, account_status=Profile.AccountStatus.ACTIVE).count()
    #
    # def dormant_referrals_count(self):
    #     """Returns the count of dormant referrals."""
    #     return Profile.objects.filter(invited_by=self.user, account_status=Profile.AccountStatus.DORMANT).count()

    def activate_account(self):
        """Activate the account when a package is purchased."""
        if self.account_status != Profile.AccountStatus.ACTIVE:
            self.account_status = Profile.AccountStatus.ACTIVE
            self.save()

    def __str__(self):
        return f'Profile of {self.user.email}'


class OTPVerification(models.Model):
    email = models.EmailField()
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_valid(self):
        return (
            not self.is_used and
            self.created_at >= timezone.now() - timedelta(minutes=5)
        )

    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))







































































































    def __str__(self):
        return self.name