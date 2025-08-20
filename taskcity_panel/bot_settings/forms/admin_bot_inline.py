from django.contrib import admin

from bot_settings.models import PlatformSynonyms, BotMessages


class BotMessagesInline(admin.StackedInline):
    model = BotMessages
    verbose_name = "Message"
    verbose_name_plural = "Messages"
    extra = 1


class PlatformSynonymsInline(admin.StackedInline):
    model = PlatformSynonyms
    verbose_name = "Synonym"
    verbose_name_plural = "Synonyms"
    extra = 1
