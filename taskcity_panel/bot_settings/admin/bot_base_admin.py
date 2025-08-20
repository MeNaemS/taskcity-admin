from typing import List, Optional
from django.contrib import admin
from itertools import accumulate
import operator
from bisect import bisect_right

from bot_settings.models import (
    BotPlatforms, PlatformSynonyms, BotPlatformRules, StringLengthConstraint
)
from bot_settings.forms import PlatformSynonymsInline, BotPlatformsForm


# Register your models here.
@admin.register(BotPlatforms)
class BotPlatformsAdmin(admin.ModelAdmin):
    form = BotPlatformsForm
    list_display = ("title", "token", "username", "webhook_url", "synonyms")
    search_fields = ("title",)
    ordering = ("title",)
    inlines = (PlatformSynonymsInline,)
    fieldsets = (
        (
            "Platform Title", {
                "fields": ("title",)
            }
        ),
        (
            "Token Validation", {
                "fields": ("token_min_length", "token_max_length", "token_nullable"),
                "description": "These settings are used to validate the platform's token.",
                "classes": ("collapse",)
            }
        ),
        (
            "Username Validation", {
                "fields": ("username_min_length", "username_max_length", "username_nullable"),
                "description": "These settings are used to validate the platform's username.",
                "classes": ("collapse",)
            }
        ),
        (
            "URL Validation", {
                "fields": ("url_min_length", "url_max_length", "url_nullable"),
                "description": "These settings are used to validate the platform's URL.",
                "classes": ("collapse",)
            }
        )
    )

    def synonyms(self, obj: BotPlatforms) -> str:
        def full_length_search(synonyms: List[PlatformSynonyms]) -> int:
            """Calculate the total length of all synonyms."""
            return sum(len(synonym.synonym) for synonym in synonyms) + 2 * (len(synonyms) - 1)

        def create_validated_list(synonyms: List[PlatformSynonyms]) -> List[PlatformSynonyms]:
            """Modifying an array according to length rules."""
            lengths: List[int] = [len(synonym.synonym) for synonym in synonyms]
            adjusted_lengths: List[int] = [lengths[0]] + [length + 2 for length in lengths[1:]]
            accumulated: List[int] = list(accumulate(adjusted_lengths, operator.add))
            idx: int = bisect_right(accumulated, MAX_LENGTH)
            return synonyms[:idx]

        MAX_LENGTH: int = 70
        related_synonyms: List[PlatformSynonyms] = obj.synonyms.all()  # type: ignore
        union_synonyms: str
        if not related_synonyms:
            union_synonyms = "No synonyms"
        elif full_length_search(related_synonyms) <= MAX_LENGTH:
            union_synonyms = ", ".join([synonym.synonym for synonym in related_synonyms])
        else:
            union_synonyms = ", ".join(
                [synonym.synonym for synonym in create_validated_list(related_synonyms)]
            ) + "..."
        return union_synonyms
    synonyms.short_description = "Synonyms"

    def get_display_value(self, rules: StringLengthConstraint, object_for_settings: str) -> str:
        message: str

        match rules:
            case _ as rule if rule.min_length is None and rule.max_length is None:
                message = "Length not specified. "
            case _ as rule if rule.min_length is not None and rule.max_length is None:
                message = f"{rule.min_length} <= {object_for_settings}. "
            case _ as rule if rule.min_length is None and rule.max_length is not None:
                message = f"{object_for_settings} <= {rule.max_length}. "
            case _ as rule if rule.min_length == rule.max_length:
                message = f"{object_for_settings} = {rules.min_length}. "
            case _:
                message = f"{rules.min_length} <= {object_for_settings} <= {rules.max_length}. "

        message += "Can be null." if rules.nullable else "Cannot be null."
        return message

    def token(self, obj: BotPlatforms) -> str:
        platform_rules: Optional[BotPlatformRules] = obj.platform_settings
        if not platform_rules:
            return "Not specified"
        return self.get_display_value(platform_rules.token, "token")
    token.short_description = "Token Settings"

    def username(self, obj: BotPlatforms) -> str:
        platform_rules: Optional[BotPlatformRules] = obj.platform_settings
        if not platform_rules:
            return "Not specified"
        return self.get_display_value(platform_rules.username, "username")
    username.short_description = "Username Settings"

    def webhook_url(self, obj: BotPlatforms) -> str:
        platform_rules: Optional[BotPlatformRules] = obj.platform_settings
        if not platform_rules:
            return "Not specified"
        return self.get_display_value(platform_rules.webhook_url, "URL")
    webhook_url.short_description = "URL Settings"
