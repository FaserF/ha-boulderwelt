"""Config flow and options flow for Boulderwelt integration."""

from __future__ import annotations

import math
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.config_entries import ConfigFlowResult
from homeassistant.core import callback

from .config_flow_base import (
    BaseConfigFlow,
    BaseOptionsFlow,
    build_number_selector,
    build_select_selector,
)
from .const import BOULDER_HALLS, DOMAIN

_HALL_COORDS: dict[str, tuple[float, float]] = {
    "Boulderwelt München Ost": (48.1186, 11.6151),
    "Boulderwelt München Süd": (48.0968, 11.5284),
    "Boulderwelt München West": (48.1449, 11.4601),
    "Boulderwelt Hamburg": (53.5511, 9.9937),
    "Boulderwelt Dortmund": (51.5136, 7.4653),
    "Boulderwelt Frankfurt": (50.1109, 8.6821),
    "Boulderwelt Karlsruhe": (49.0069, 8.4037),
    "Boulderwelt Regensburg": (49.0134, 12.1016),
}


def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def _hall_options(hass: Any) -> tuple[list[dict[str, str]], str]:
    lat = getattr(getattr(hass, "config", None), "latitude", None)
    lon = getattr(getattr(hass, "config", None), "longitude", None)
    ranked: list[tuple[float, str, str]] = []
    for hall in sorted(BOULDER_HALLS):
        if lat is not None and lon is not None and hall in _HALL_COORDS:
            km = _haversine_km(float(lat), float(lon), *_HALL_COORDS[hall])
            ranked.append((km, hall, f"{hall} (~{km:.0f} km)"))
        else:
            ranked.append((9999.0, hall, hall))
    ranked.sort(key=lambda item: (item[0], item[1]))
    return ([{"value": h, "label": lbl} for _, h, lbl in ranked], ranked[0][1])


class BoulderweltConfigFlow(BaseConfigFlow, domain=DOMAIN):  # type: ignore
    """Handle a config flow for Boulderwelt."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step with nearest-hall geolocation sorting."""
        errors: dict[str, str] = {}

        if user_input is not None:
            await self.async_set_unique_id(user_input["boulder_hall"])
            self._abort_if_unique_id_configured()
            return await self.async_finish_with_privacy(
                title=user_input["boulder_hall"], data=user_input
            )

        options, nearest = _hall_options(self.hass)
        return self.async_show_start_screen(
            vol.Schema(
                {
                    vol.Required(
                        "boulder_hall", default=nearest
                    ): build_select_selector(options),
                    vol.Optional("scan_interval", default=5): build_number_selector(
                        1, 60, step=1, unit="min"
                    ),
                }
            ),
            errors=errors,
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Reconfigure selected boulder hall or polling interval."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            return await self.async_reconfigure_entry(
                user_input, title=user_input["boulder_hall"]
            )
        options, nearest = _hall_options(self.hass)
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        "boulder_hall", default=entry.data.get("boulder_hall", nearest)
                    ): build_select_selector(options),
                    vol.Optional(
                        "scan_interval", default=int(entry.data.get("scan_interval", 5))
                    ): build_number_selector(1, 60, step=1, unit="min"),
                }
            ),
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: Any) -> Any:
        """Get the options flow for this handler."""
        return BoulderweltOptionsFlowHandler()


class BoulderweltOptionsFlowHandler(BaseOptionsFlow):
    """Handle an options flow for Boulderwelt."""

    async def async_step_init(self, user_input: Any = None) -> Any:
        """Manage the options."""
        if user_input is not None:
            return self.async_save_options(user_input)
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {
                    vol.Optional(
                        "scan_interval",
                        default=int(self.get_option("scan_interval", 5)),
                    ): build_number_selector(1, 60, step=1, unit="min")
                }
            ),
        )
