from enum import Enum, EnumMeta
from typing import Union


class StorageResolutionMeta(EnumMeta):
    def __contains__(self, item: object) -> bool:
        try:
            self(item)
        except (ValueError, TypeError):
            return False
        else:
            return True


class StorageResolution(Enum, metaclass=StorageResolutionMeta):
    STANDARD = 60
    HIGH = 1


def normalize_storage_resolution(value: Union[StorageResolution, int]) -> Union[StorageResolution, int]:
    # Only convert documented integers. True and 1.0 also compare equal to 1.
    return StorageResolution(value) if type(value) is int else value
