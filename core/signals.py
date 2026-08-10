from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile


# CREATE PROFILE WHEN USER CREATED
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):

    if created:

        # if user is admin
        if instance.is_superuser:
            role = "ADMIN"
        else:
            role = "STUDENT"

        Profile.objects.create(
            user=instance,
            role=role
        )


# SAVE PROFILE
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):

    if hasattr(instance, "profile"):
        instance.profile.save()