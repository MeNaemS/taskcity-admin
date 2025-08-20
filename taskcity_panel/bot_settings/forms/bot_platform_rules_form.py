from typing import Optional
from django import forms
from logging import Logger, getLogger

from bot_settings.models import BotPlatforms, BotPlatformRules, StringLengthConstraint

logger: Logger = getLogger("bot_settings.forms")


class BotPlatformsForm(forms.ModelForm):
    # Fields for token
    token_min_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Token: min length",
        min_value=0,
        help_text="Minimum length for bot token",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    token_max_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Token: max length",
        min_value=0,
        help_text="Maximum length for bot token",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    token_nullable: forms.BooleanField = forms.BooleanField(
        required=False,
        label="Token: can be null",
        help_text="Whether token can be null"
    )

    # Fields for username
    username_min_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Username: min length",
        min_value=0,
        help_text="Minimum length for bot username",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    username_max_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Username: max length",
        min_value=0,
        help_text="Maximum length for bot username",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    username_nullable: forms.BooleanField = forms.BooleanField(
        required=False,
        label="Username: can be null",
        help_text="Whether username can be null"
    )
    
    # Fields for url
    url_min_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Url: min length",
        min_value=0,
        help_text="Minimum length for bot url",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    url_max_length: forms.IntegerField = forms.IntegerField(
        required=False,
        label="Url: max length",
        min_value=0,
        help_text="Maximum length for bot url",
        widget=forms.NumberInput(attrs={"style": "width: 100px;"})
    )
    url_nullable: forms.BooleanField = forms.BooleanField(
        required=False,
        label="Url: can be null",
        help_text="Whether url can be null"
    )

    class Meta:
        model = BotPlatforms
        fields = "__all__"

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            # Handling possible errors when creating a form.
            try:
                rules: Optional[BotPlatformRules] = self.instance.platform_settings
                if rules:
                    self.initial.update(
                        {
                            "token_min_length": rules.token.min_length,
                            "token_max_length": rules.token.max_length,
                            "token_nullable": rules.token.nullable,

                            "username_min_length": rules.username.min_length,
                            "username_max_length": rules.username.max_length,
                            "username_nullable": rules.username.nullable,

                            "url_min_length": rules.webhook_url.min_length,
                            "url_max_length": rules.webhook_url.max_length,
                            "url_nullable": rules.webhook_url.nullable,
                        }
                    )
            except (BotPlatformRules.DoesNotExist, AttributeError) as err:
                self.add_error(None, "An error occurred while creating fields.")
                logger.critical(
                    f"CRITICAL: BotPlatforms(pk={self.instance.pk}) has broken settings. "
                    f"Related BotPlatformRules is missing or corrupted. Error: {err}",
                    exc_info=True
                )
            except StringLengthConstraint.DoesNotExist as err:
                self.add_error(None, "An error occurred while creating fields.")
                logger.critical(
                    f"CRITICAL: StringLengthConstraint missing for BotPlatforms(pk={self.instance.pk}). "
                    f"This should never happen. Error: {err}",
                    exc_info=True
                )

    def save(self, commit=True):
        def update_settings_data(
            cleaned_data,
            settings_field: StringLengthConstraint,
            prefix: str
        ) -> None:
            settings_field.min_length = cleaned_data[f"{prefix}_min_length"]
            settings_field.max_length = cleaned_data[f"{prefix}_max_length"]
            settings_field.nullable = cleaned_data[f"{prefix}_nullable"]
            settings_field.save(update_fields=["min_length", "max_length", "nullable"])

        def create_settings_data(
            cleaned_data,
            prefix: str
        ) -> int:
            return StringLengthConstraint.objects.create(
                min_length=cleaned_data[f"{prefix}_min_length"],
                max_length=cleaned_data[f"{prefix}_max_length"],
                nullable=cleaned_data[f"{prefix}_nullable"]
            ).id

        instance: BotPlatforms = super().save(commit=False)

        if instance.platform_settings:
            # Updating token settings.
            update_settings_data(self.cleaned_data, instance.platform_settings.token, "token")

            # Updating username settings.
            update_settings_data(self.cleaned_data, instance.platform_settings.username, "username")

            # Updating URL settings.
            update_settings_data(self.cleaned_data, instance.platform_settings.webhook_url, "url")
        else:
            # Creating fields with settings.
            token_id: int = create_settings_data(self.cleaned_data, "token")
            username_id: int = create_settings_data(self.cleaned_data, "username")
            url_id: int = create_settings_data(self.cleaned_data, "url")

            platform_rule: BotPlatformRules = BotPlatformRules.objects.create(
                token_id=token_id,
                username_id=username_id,
                webhook_url_id=url_id
            )
            instance.platform_settings = platform_rule
        
        if commit:
            instance.save()
        return instance

    def field_length_validation(self, prefix: str) -> None:
        if (
            self.cleaned_data.get(f"{prefix}_min_length") is not None and
            self.cleaned_data.get(f"{prefix}_max_length") is not None
        ):
            if self.cleaned_data[f"{prefix}_min_length"] > self.cleaned_data[f"{prefix}_max_length"]:
                self.add_error(
                    f"{prefix}_min_length",
                    "The minimum length cannot be greater than the maximum."
                )

    def clean(self):
        cleaned_data = super().clean()

        # Field validation.
        self.field_length_validation("token")
        self.field_length_validation("username")
        self.field_length_validation("url")

        return cleaned_data
