from enum import Enum
import json
from typing import Optional, Set

from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.utils.translation import gettext_lazy as _


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)

# Create your models here.
class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(_('email address'), unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    def close_account(self):
        self.is_active = False
        self.save()


class LegacyRailsIdentity(models.Model):
    password_digest = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField(unique=True)
    login_attempts = models.IntegerField(blank=True, null=True)
    unlock_in = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'identities'


class LinkedinConnection(models.Model):
    uid = models.TextField(unique=True, blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    data = models.JSONField(blank=True, null=True)
    encrypted_token_backup = models.TextField(blank=True, null=True)
    token_expires_at = models.DateTimeField(blank=True, null=True)
    token_temp = models.TextField(blank=True, null=True)
    encrypted_token = models.TextField(blank=True, null=True)
    encrypted_token_iv = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'linkedin_connections'
        

def get_allowed_countries(partner_settings: Optional[dict]) -> Set[str]:
    """Get set of allowed country codes from partner settings"""
    if not partner_settings:
        return {"US", "IN", "GB", "CA"}
        
    try:
        enabled_countries = partner_settings.get("enabled_countries")
        if not enabled_countries:
            return {"US", "IN", "GB", "CA"}
            
        # Parse JSON string if needed
        if isinstance(enabled_countries, str):
            enabled_countries = json.loads(enabled_countries)
            
        return set(enabled_countries)
    except (json.JSONDecodeError, AttributeError):
        return {"US", "IN", "GB", "CA"}