from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Feedback(models.Model):
    id = models.BigAutoField(primary_key=True)
    feedback_type = models.TextField(blank=True, null=True)
    importance = models.IntegerField(blank=True, null=True)
    feedback_text = models.TextField(blank=True, null=True)
    nps_score = models.IntegerField(blank=True, null=True)
    user = models.ForeignKey(User, models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    # admin = models.ForeignKey(Admins, models.DO_NOTHING, blank=True, null=True)
    archived = models.BooleanField(blank=True, null=True)
    image_id = models.CharField(blank=True, null=True)
    image_filename = models.CharField(blank=True, null=True)
    image_size = models.CharField(blank=True, null=True)
    image_content_type = models.CharField(blank=True, null=True)
    category = models.CharField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "feedbacks"
