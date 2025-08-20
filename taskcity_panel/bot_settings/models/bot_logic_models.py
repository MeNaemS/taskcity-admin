from typing import Optional

from django.db import models
from django.core.exceptions import ValidationError


# Create your models here.
class BotWays(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    unique_title: models.CharField = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Title",
        db_index=True
    )

    def __str__(self) -> str:
        return self.unique_title

    class Meta:
        db_table = "bot_ways"
        verbose_name = "Bot Way"
        verbose_name_plural = "Bot Ways"
        ordering = ["unique_title"]


class BotWayStates(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    unique_title: models.CharField = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        unique=False,
        verbose_name="Title",
        db_index=True
    )
    previous_state: models.ForeignKey[Optional["BotWayStates"]] = models.ForeignKey(
        "bot_settings.BotWayStates",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="Previous State"
    )
    way: models.ForeignKey["BotWays"] = models.ForeignKey(
        "bot_settings.BotWays",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Way",
        related_name="states"
    )

    def __str__(self) -> str:
        return f"State(unique_title={self.unique_title}, way={self.way.unique_title})"

    class Meta:
        db_table = "bot_way_states"
        verbose_name = "Bot State"
        verbose_name_plural = "Bot States"
        ordering = ["unique_title"]


class BotMessages(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    unique_title: models.CharField = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        unique=True,
        verbose_name="Title",
        db_index=True
    )
    way: models.ForeignKey[Optional["BotWays"]] = models.ForeignKey(
        "bot_settings.BotWays",
        on_delete=models.CASCADE,
        related_name="messages",
        null=True,
        blank=True,
        verbose_name="Way",
    )
    state: models.ForeignKey[Optional["BotWayStates"]] = models.ForeignKey(
        "bot_settings.BotWayStates",
        on_delete=models.CASCADE,
        related_name="messages",
        null=True,
        blank=True,
        verbose_name="State"
    )
    message: models.TextField = models.TextField(null=False, blank=False, verbose_name="Message")

    def __str__(self) -> str:
        return self.unique_title

    class Meta:
        db_table = "bot_messages"
        verbose_name = "Bot Message"
        verbose_name_plural = "Bot Messages"
        ordering = ["unique_title"]

    def clean(self) -> None:
        if not self.way and not self.state:
            raise ValidationError("Way and State cannot be None at the same time.")


class BotMessageImages(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    image: models.ImageField = models.ImageField(
        upload_to="bot_message_images",
        null=False,
        blank=False,
        verbose_name="Image"
    )
    message: models.ForeignKey["BotMessages"] = models.ForeignKey(
        "bot_settings.BotMessages",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Message"
    )

    def __str__(self) -> str:
        return f"Image for Message(unique_title={self.message.unique_title})"

    class Meta:
        db_table = "bot_message_images"
        verbose_name = "Bot Message Image"
        verbose_name_plural = "Bot Message Images"


class BotMessageButtons(models.Model):
    class ButtonTypes(models.TextChoices):
        inline = "inline", "Inline"
        keyboard = "keyboard", "Keyboard"

    id: models.IntegerField = models.AutoField(primary_key=True)
    message: models.ForeignKey["BotMessages"] = models.ForeignKey(
        "bot_settings.BotMessages",
        on_delete=models.CASCADE,
        related_name="buttons",
        null=False,
        blank=False,
        verbose_name="Message"
    )
    text: models.CharField = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name="Button text"
    )
    type: models.CharField = models.CharField(
        max_length=15,
        null=False,
        blank=False,
        choices=ButtonTypes
    )
    way: models.ForeignKey["BotWays"] = models.ForeignKey(
        "bot_settings.BotWays",
        on_delete=models.CASCADE,
        related_name="buttons",
        null=False,
        blank=False,
        verbose_name="Way"
    )
    state: models.ForeignKey[Optional["BotWayStates"]] = models.ForeignKey(
        "bot_settings.BotWayStates",
        on_delete=models.CASCADE,
        related_name="buttons",
        null=True,
        blank=True,
        verbose_name="State"
    )

    def __str__(self) -> str:
        return (
            f"Button(type={self.type}, for_message={self.message.unique_title}, "
            f"to={self.way.unique_title}, text={self.text})"
        )

    class Meta:
        db_table = "bot_message_buttons"
        verbose_name = "Bot Message Button"
        verbose_name_plural = "Bot Message Buttons"
