"""Reading configs from files. Deserialization of configs based on the scheme."""
from os import getenv
from pathlib import Path
from adaptix import Retort
from dynaconf import Dynaconf

from configs.configs_schema import Configs

BASE_DIR = Path(__file__).resolve().parent.parent.parent
retort: Retort = Retort()
settings: Configs = retort.load(
    Dynaconf(
        settings_files=[
            BASE_DIR / "configs" / "settings.toml",
            BASE_DIR / "configs" / "secrets.toml",
        ],
        env=getenv("ENV_FOR_DYNACONF", "default"),
        environments=True,
        load_dotenv=True,
        merge_enabled=True
    ),
    Configs
)
