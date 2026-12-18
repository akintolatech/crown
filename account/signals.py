from django.db.models.signals import post_save
from django.dispatch import receiver

from account.models import User, Rank, Profile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        default_rank = Rank.objects.filter(level=1).first()
        Profile.objects.create(
            user=instance,
            rank=default_rank,
            gems=10,
            coins=1000
        )

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    # Use hasattr to check if the profile exists before trying to save it
    if hasattr(instance, 'profile'):
        instance.profile.save()

