from django.contrib import admin
from unfold.admin import ModelAdmin

from . import models

admin.site.register(models.Redirect, ModelAdmin)
