from django.conf import settings
from django.db import models


class TransactionalSubscription(models.Model):
    EMAIL_LIST_CHOICES = [
        ('project_check_ins', 'Project Check-ins'),
        ('unread_chat_messages', 'Unread Chat Messages'),
        ('product_updates', 'Product Updates'),
        ('partner_funded_programs', 'Partner Funded Programs'),
        ('user_research', 'User Research'),
    ]

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    email_list = models.CharField(
        max_length=255,
        choices=EMAIL_LIST_CHOICES,
        verbose_name='Email List',
        help_text='The transactional email list the user is subscribed to.'
    )
    enabled = models.BooleanField(default=True)

    class Meta:
        unique_together = [('user', 'email_list')]
        indexes = [
            models.Index(fields=['user', 'email_list']),
        ]

    def __str__(self):
        status = 'Enabled' if self.enabled else 'Disabled'
        return f"{self.user.email} - {self.get_email_list_display()} ({status})"
