import json
import os
from typing import Any

SETTINGS_FILE = os.path.join(os.path.dirname(__file__), "..", "settings.json")

_DEFAULTS: dict[str, Any] = {
    "staff_role_id":      None,
    "ticket_category_id": None,
    "log_channel_id":     None,
}


def _load() -> dict:
    if not os.path.exists(SETTINGS_FILE):
        return {}
    with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(data: dict) -> None:
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get(guild_id: int, key: str) -> Any:
    data = _load()
    guild = data.get(str(guild_id), {})
    return guild.get(key, _DEFAULTS.get(key))


def set_value(guild_id: int, key: str, value: Any) -> None:
    data = _load()
    gid  = str(guild_id)
    if gid not in data:
        data[gid] = {}
    data[gid][key] = value
    _save(data)


def get_all(guild_id: int) -> dict:
    data = _load()
    saved = data.get(str(guild_id), {})
    return {**_DEFAULTS, **saved}
