from typing import Optional

from django.db import models
from django.core.validators import MinLengthValidator

from bot_settings.models.bot_settings_models import BotPlatformRules


# Create your models here.
class BotPlatforms(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    title: models.CharField = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Title",
        db_index=True
    )
    platform_settings: models.ForeignKey[Optional["BotPlatformRules"]] = models.ForeignKey(
        "bot_settings.BotPlatformRules",
        related_name="platform_settings",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="Platform Settings"
    )

    def __str__(self) -> str:
        return self.title
    
    class Meta:
        db_table = "bot_platforms"
        verbose_name = "Bot Platform"
        verbose_name_plural = "Bot Platforms"
        ordering = ["title"]


class PlatformSynonyms(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    platform: models.ForeignKey["BotPlatforms"] = models.ForeignKey(
        "bot_settings.BotPlatforms",
        related_name="synonyms",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Platform"
    )
    synonym: models.CharField = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Synonym",
        db_index=True
    )

    def __str__(self) -> str:
        return self.synonym

    class Meta:
        db_table = "platform_synonyms"
        verbose_name = "Platform Synonym"
        verbose_name_plural = "Platform Synonyms"
        ordering = ["synonym"]


class BotNames(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    unique_title: models.CharField = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Title",
        db_index=True
    )
    name: models.CharField = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name="Name" 
    )
    url: models.URLField = models.URLField(
        max_length=269,
        validators=[MinLengthValidator(14)],
        null=False,
        blank=False,
        verbose_name="Bot URL"
    )
    token: models.CharField = models.CharField(
        max_length=85,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Token"
    )
    platform: models.ForeignKey["BotPlatforms"] = models.ForeignKey(
        "bot_settings.BotPlatforms",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Platform"
    )
    active: models.BooleanField = models.BooleanField(
        default=False,
        verbose_name="Active",
        null=False, 
        blank=False
    )

    def __str__(self) -> str:
        return self.unique_title

    class Meta:
        db_table = "bot_names"
        verbose_name = "Bot Name"
        verbose_name_plural = "Bot Names"
        ordering = ["name"]
