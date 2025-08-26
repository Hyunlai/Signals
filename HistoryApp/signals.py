from django.db.models.signals import post_save
from django.dispatch import receiver
from tweets.models import Tweet
from .models import History
from django.utils import timezone

@receiver(post_save, sender=Tweet)
def create_tweet_history(sender, instance, created, **kwargs):
    if created:
        local_time = timezone.localtime(instance.createdAt)
        formatted_date = local_time.strftime("%Y-%m-%d %H:%M:%S")
        History.objects.create(
            user=instance.user,
            method='POST',
            tweet=instance,
            summary=f"{instance.user.username} created tweet with content '{instance.content}' at {formatted_date}"
        )
