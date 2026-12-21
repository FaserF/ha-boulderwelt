import logging
from typing import Any

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import ATTRIBUTION, DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass: Any, entry: Any, async_add_entities: Any) -> None:
    """Set up Boulderwelt binary sensor based on a config entry."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    boulder_hall = entry.data["boulder_hall"]

    async_add_entities(
        [BoulderweltHighOccupancySensor(coordinator, boulder_hall, entry.entry_id)],
        True,
    )


class BoulderweltHighOccupancySensor(CoordinatorEntity, BinarySensorEntity):
    """Representation of a Boulderwelt high occupancy binary sensor."""

    _attr_has_entity_name = True
    _attr_translation_key = "highly_occupied"
    _attr_device_class = BinarySensorDeviceClass.OCCUPANCY
    _attr_entity_registry_enabled_default = False

    def __init__(self, coordinator: Any, name: Any, entry_id: Any) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._name = name
        self._attr_unique_id = f"{entry_id}_high_occupancy"

        from homeassistant.helpers.device_registry import DeviceInfo

        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name=name,
            manufacturer="Boulderwelt",
            model="Crowd Indicator",
            configuration_url=coordinator.url,
        )

    @property
    def is_on(self) -> Any:
        """Return true if the hall is highly occupied."""
        if self.coordinator.data is None:
            return None

        level = self.coordinator.data.get("level", 0)
        # Threshold for highly occupied (75% as default)
        return level >= 75

    @property
    def extra_state_attributes(self) -> Any:
        """Return the state attributes."""
        return {"attribution": ATTRIBUTION, "hall_name": self._name, "threshold": 75}
