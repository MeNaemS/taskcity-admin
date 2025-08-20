from typing import Set, TypedDict
from dataclasses import dataclass


class Platforms(TypedDict):
    Telegram: Set[str]
    WhatsApp: Set[str]
    Viber: Set[str]
    Facebook_Messenger: Set[str]
    Instagram: Set[str]
    VK: Set[str]
    Odnoklassniki: Set[str]
    Mail_ru_Agent: Set[str]
    Yandex_Messenger: Set[str]
    Line: Set[str]
    KakaoTalk: Set[str]
    WeChat: Set[str]
    Discord: Set[str]
    Slack: Set[str]
    Microsoft_Teams: Set[str]
    Snapchat: Set[str]
    Signal: Set[str]
    Threema: Set[str]
    Element_Matrix: Set[str]
    Kik: Set[str]
    Botpress: Set[str]
    Tilda: Set[str]
    Jivo: Set[str]
    Tidio: Set[str]
    LiveChat: Set[str]


class Associations(TypedDict):
    Facebook_Messenger: str
    Mail_ru_Agent: str
    Yandex_Messenger: str
    Microsoft_Teams: str
    Element_Matrix: str


class DataDict(TypedDict):
    platforms: Platforms
    associations: Associations


class StringLengthConstraint(TypedDict):
    min_length: int | None
    max_length: int | None
    nullable: bool


class DataPlatformSettings(TypedDict):
    token: StringLengthConstraint
    username: StringLengthConstraint
    webhook_url: StringLengthConstraint


class PlatformSettings(TypedDict):
    Telegram: DataPlatformSettings
    WhatsApp: DataPlatformSettings
    Viber: DataPlatformSettings
    Facebook_Messenger: DataPlatformSettings
    Instagram: DataPlatformSettings
    VK: DataPlatformSettings
    Odnoklassniki: DataPlatformSettings
    Mail_ru_Agent: DataPlatformSettings
    Yandex_Messenger: DataPlatformSettings
    Line: DataPlatformSettings
    KakaoTalk: DataPlatformSettings
    WeChat: DataPlatformSettings
    Discord: DataPlatformSettings
    Element_Matrix: DataPlatformSettings


@dataclass(slots=True)
class Data:
    platforms: Platforms
    associations: Associations
    platform_settings: PlatformSettings
