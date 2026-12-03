import json
from pathlib import Path


def read_json(path: str) -> list[dict[str, object]]:
    raw = Path(path).read_text(encoding="utf-8")
    data = json.loads(raw)

    if not isinstance(data, list):
        raise TypeError("endpoint must be list")

    return data


def to_json(obj: object) -> str:
    data = json.dumps(obj)
    return data


def get_int_value(raw: dict[str, object], value_name: str) -> int:
    value = raw.get(value_name)
    if not isinstance(value, int):
        raise TypeError(f"{value_name} must be an integer")

    return value


def get_float_value(raw: dict[str, object], value_name: str) -> float:
    value = raw.get(value_name)
    if not isinstance(value, float):
        raise TypeError(f"{value_name} must be an integer")

    return value


def get_str_value(raw: dict[str, object], value_name: str, default_value: str) -> str:
    value = raw.get(value_name, default_value)
    if not isinstance(value, str):
        raise TypeError(value_name + " must be a string")

    return value


def get_list_str_value(raw: dict[str, object], value_name: str) -> list[str]:
    value = raw.get(value_name)
    if not (isinstance(value, list) and all(isinstance(x, str) for x in value)):
        raise TypeError(value_name + " must be a list of strings")

    return value


def get_list_int_value(raw: dict[str, object], value_name: str) -> list[int]:
    value = raw.get(value_name)
    if not (isinstance(value, list) and all(isinstance(x, int) for x in value)):
        raise TypeError(value_name + " must be a list of integers")

    return value


def get_dict_int_int_value(raw: dict[str, object], value_name: str) -> dict[int, int]:
    value = raw.get(value_name)
    if not (
        isinstance(value, dict)
        and all(type(k) is int and type(v) is int for k, v in value.items())
    ):
        raise TypeError(value_name + " must be a dictionary")

    return value
