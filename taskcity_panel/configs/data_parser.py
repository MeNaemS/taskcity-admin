from adaptix import Retort, name_mapping
from json import load
from configs.data_schema import Data, DataDict, Platforms, PlatformSettings
from configs.configs import BASE_DIR

data_dict: DataDict = load(open(BASE_DIR / "data" / "platforms.json", "r", encoding="utf-8"))
retort: Retort = Retort(
    recipe=[
        name_mapping(
            Platforms,
            map=data_dict["associations"]  # type: ignore
        ),
        name_mapping(
            PlatformSettings,
            map=data_dict["associations"]  # type: ignore
        )
    ]   
)
data: Data = retort.load(
    data_dict,
    Data
)
