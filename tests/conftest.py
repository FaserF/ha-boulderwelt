"""Fixtures for tests."""

import pytest


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable custom integrations."""
    yield


@pytest.fixture(autouse=True)
def stub_panel_custom_dependency(hass):
    """Mark http/frontend/panel_custom as loaded in headless unit tests."""
    hass.config.components.add("http")
    hass.config.components.add("frontend")
    hass.config.components.add("panel_custom")
    yield
