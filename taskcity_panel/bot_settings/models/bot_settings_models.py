from django.db import models
from django.core.exceptions import ValidationError


# Create your models here.
class StringLengthConstraint(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    max_length: models.IntegerField = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Max Length"
    )
    min_length: models.IntegerField = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Min Length",
    )
    nullable: models.BooleanField = models.BooleanField(
        null=False,
        blank=False,
        default=False,
        verbose_name="Nullable"
    )

    def __str__(self) -> str:
        min_val: str = self.min_length if self.min_length is not None else "no min"
        max_val: str = self.max_length if self.max_length is not None else "no max"
        nullable_str: str = "nullable" if self.nullable else "not nullable"
        return f"{min_val} – {max_val} chars, {nullable_str}"

    class Meta:
        db_table = "string_length_constraints"
        verbose_name = "String Length Constraint"
        verbose_name_plural = "String Length Constraints"

    def clean(self) -> None:
        if self.max_length is not None and self.min_length is not None:
            if self.min_length > self.max_length:
                raise ValidationError("The maximum value cannot be less than the minimum.")


class BotPlatformRules(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    token: models.ForeignKey["StringLengthConstraint"] = models.ForeignKey(
        "bot_settings.StringLengthConstraint",
        related_name="bot_settings_token",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Token Validation Constraint"
    )
    username: models.ForeignKey["StringLengthConstraint"] = models.ForeignKey(
        "bot_settings.StringLengthConstraint",
        related_name="bot_settings_username",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Username Validation Constraint"
    )
    webhook_url: models.ForeignKey["StringLengthConstraint"] = models.ForeignKey(
        "bot_settings.StringLengthConstraint",
        related_name="bot_settings_webhook_url",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="URL Validation Constraint"
    )

    def __str__(self) -> str:
        return (
            f"BotSettings [Token: {self.token}, Username: {self.username}, "
            f"URL: {self.webhook_url}]"
        )

    class Meta:
        db_table = "bot_platform_rules"
        verbose_name = "Bot Settings"
        verbose_name_plural = "Bot Settings"
