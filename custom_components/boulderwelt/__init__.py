from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .coordinator import BoulderweltDataUpdateCoordinator
from .frontend import async_setup_frontend
from .pii_migration import async_sanitize_entry_and_registry

PLATFORMS = [Platform.SENSOR, Platform.BINARY_SENSOR, Platform.UPDATE]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Boulderwelt from a config entry."""
    await async_sanitize_entry_and_registry(hass, entry, "Boulderwelt")
    boulder_hall = entry.data["boulder_hall"]
    # Scan interval can be updated via options flow, fallback to entry data or default 5
    scan_interval = entry.options.get(
        "scan_interval", entry.data.get("scan_interval", 5)
    )

    coordinator = BoulderweltDataUpdateCoordinator(hass, boulder_hall, scan_interval)

    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    entry.async_create_background_task(
        hass,
        coordinator.async_refresh(),
        f"{DOMAIN}_first_refresh_{entry.entry_id}",
    )

    # Listen for option updates
    entry.async_on_unload(entry.add_update_listener(update_listener))

    show_sidebar = bool(entry.options.get("show_in_sidebar", False))
    entry.async_on_unload(
        await async_setup_frontend(hass, show_in_sidebar=show_sidebar)
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)

    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)

    return unload_ok


async def update_listener(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Update listener."""
    await hass.config_entries.async_reload(entry.entry_id)
