from django.conf import settings
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.utils import timezone


class Chat(models.Model):
    id = models.BigAutoField(primary_key=True)
    chattable_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    chattable_id = models.PositiveIntegerField(blank=True, null=True)
    chattable = GenericForeignKey('chattable_type', 'chattable_id')
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='chats')

    class Meta:
        managed = True
        db_table = 'chats'

    def save(self, *args, **kwargs):
        if self.created_at and timezone.is_naive(self.created_at):
            self.created_at = timezone.make_aware(self.created_at)
        if self.updated_at and timezone.is_naive(self.updated_at):
            self.updated_at = timezone.make_aware(self.updated_at)
        super().save(*args, **kwargs)

class Message(models.Model):
    id = models.BigAutoField(primary_key=True)
    chat = models.ForeignKey(Chat, models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, models.DO_NOTHING, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    is_read = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'messages'
