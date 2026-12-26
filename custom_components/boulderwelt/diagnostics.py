"""Diagnostics support for Boulderwelt."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN

TO_REDACT = {
    "password",
    "username",
    "email",
    "token",
    "cookie",
    "api_key",
    "secret",
    "title",
}
ISSUE_KEYS_TO_REDACT = {
    "password",
    "username",
    "email",
    "token",
    "cookie",
    "api_key",
}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return redacted diagnostics for a Boulderwelt config entry."""
    coordinator = hass.data.get(DOMAIN, {}).get(entry.entry_id)
    return {
        "entry": {
            "entry_id": entry.entry_id,
            "version": entry.version,
            "title": async_redact_data({"title": entry.title}, TO_REDACT)["title"],
            "data": async_redact_data(dict(entry.data), TO_REDACT),
            "options": async_redact_data(dict(entry.options), TO_REDACT),
        },
        "last_update_success": (
            getattr(coordinator, "last_update_success", False)
            if coordinator is not None
            else False
        ),
    }
