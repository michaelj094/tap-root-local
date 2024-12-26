from django.db import models
from django.core.cache import cache


class Redirect(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    old_url = models.CharField(max_length=255, unique=True)
    new_url = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.old_url} -> {self.new_url}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        cache.set(self.old_url, self.new_url, timeout=60 * 60)  # TODO

    def delete(self, *args, **kwargs):
        cache.delete(self.old_url)
        super().delete(*args, **kwargs)
