from django.contrib import admin

from bot_settings.models import BotWays
from bot_settings.forms import BotMessagesInline


# Register your models here.
@admin.register(BotWays)
class BotWaysAdmin(admin.ModelAdmin):
    list_display = ("unique_title", "number_of_messages")
    search_fields = ("unique_title",)
    ordering = ("unique_title",)
    inlines = (BotMessagesInline,)

    def number_of_messages(self, obj: BotWays) -> int:
        return obj.messages.count()  # type: ignore
    number_of_messages.short_description = "Number of Messages"
