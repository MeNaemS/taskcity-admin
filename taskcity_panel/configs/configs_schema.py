from typing import Literal, List
from dataclasses import dataclass


@dataclass(slots=True)
class DataBase:
    engine: Literal[
        "django.db.backends.postgresql",
        "django.db.backends.mysql",
        "django.db.backends.oracle",
        "django.db.backends.sqlite3"
    ]
    host: str
    port: int
    name: str
    username: str
    password: str


@dataclass(slots=True)
class Redis:
    host: str
    port: int
    prefix: str
    password: str


@dataclass(slots=True)
class Django:
    allowed_hosts: List[str]
    csrf_trusted_origins: List[str]
    secret_key: str


@dataclass(slots=True)
class Configs:
    debug: bool
    log_level: Literal["INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL"]
    database: DataBase
    redis: Redis
    django: Django
