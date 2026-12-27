import logging
from datetime import timedelta
from typing import Any

from homeassistant.helpers import aiohttp_client
from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

try:
    from homeassistant.helpers.update_coordinator import (  # type: ignore[attr-defined]
        UpdateFailedUnreachable,
    )
except ImportError:
    UpdateFailedUnreachable = UpdateFailed  # type: ignore[misc, assignment]
from homeassistant.util import dt as dt_util

from .const import BOULDER_HALL_URLS, DOMAIN

_LOGGER = logging.getLogger(__name__)


class BoulderweltDataUpdateCoordinator(DataUpdateCoordinator):
    """Class to manage fetching Boulderwelt data."""

    def __init__(self, hass: Any, boulder_hall: Any, scan_interval: Any) -> None:
        """Initialize."""
        self.boulder_hall = boulder_hall
        self.url = BOULDER_HALL_URLS[boulder_hall]

        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}_{boulder_hall}",
            update_interval=timedelta(minutes=scan_interval),
        )

    async def _async_update_data(self) -> Any:
        """Fetch data from API."""
        current_time = dt_util.now().time()

        # Boulderwelt halls are usually closed at night.
        # The API might be down or return static data.
        # Use 00:00 to 07:00 as closed window (Munich halls open at 07:00)
        # Hamburg/Dortmund etc might differ, but this is a safe "night" range.
        start_time = dt_util.parse_time("00:00")
        end_time = dt_util.parse_time("07:00")
        if start_time and end_time and start_time <= current_time < end_time:
            _LOGGER.debug("Hall is closed (00:00 - 07:00), returning 0%% occupancy")
            return {"level": 0}

        try:
            import aiohttp

            session = aiohttp_client.async_get_clientsession(self.hass)
            _LOGGER.debug("Fetching data for %s from %s", self.boulder_hall, self.url)

            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "application/json",
            }

            timeout = aiohttp.ClientTimeout(total=12)
            last_err: TimeoutError | None = None
            for attempt in range(2):
                try:
                    async with session.get(
                        self.url,
                        timeout=timeout,
                        headers=headers,
                    ) as response:
                        response.raise_for_status()
                        try:
                            data = await response.json(content_type=None)
                        except (ValueError, aiohttp.ContentTypeError) as err:
                            _LOGGER.error(
                                "Failed to parse JSON response from %s: %s",
                                self.boulder_hall,
                                err,
                            )
                            raise UpdateFailed(f"Invalid JSON response: {err}") from err

                        _LOGGER.debug(
                            "Received data for %s: %s", self.boulder_hall, data
                        )

                        if data.get("success") is True and "level" in data:
                            return data

                        if data.get("success") is False:
                            _LOGGER.debug(
                                "API returned success: False for %s, hall is likely closed",
                                self.boulder_hall,
                            )
                            return {"level": 0, "success": False}

                        raise UpdateFailed(f"Invalid API response: {data}")
                except TimeoutError as err:
                    last_err = err
                    if attempt == 0:
                        _LOGGER.debug(
                            "Timeout fetching data for %s (attempt %d), retrying: %s",
                            self.boulder_hall,
                            attempt + 1,
                            err,
                        )
                        continue
            assert last_err is not None
            raise last_err

        except UpdateFailed:
            raise
        except TimeoutError as err:
            _LOGGER.error("Timeout fetching data for %s: %s", self.boulder_hall, err)
            raise UpdateFailedUnreachable(f"Timeout communicating with API: {err}") from err
        except aiohttp.ClientError as err:
            _LOGGER.error(
                "Client error fetching data for %s: %s", self.boulder_hall, err
            )
            raise UpdateFailedUnreachable(f"Error communicating with API: {err}") from err
        except Exception as err:
            _LOGGER.error("Error fetching data for %s: %s", self.boulder_hall, err)
            raise UpdateFailedUnreachable(f"Error communicating with API: {err}") from err
