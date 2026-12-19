<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=Boulderwelt&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Fetch%20Boulderwelt%20full%20utilization%20for%20Homeassistant&descAlignY=68&descSize=18" alt="Boulderwelt Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# Boulderwelt

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-boulderwelt/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-boulderwelt/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-boulderwelt/latest/boulderwelt.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-boulderwelt/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-boulderwelt?style=flat-square)](https://github.com/FaserF/ha-boulderwelt/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-boulderwelt.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-boulderwelt&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=boulderwelt)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-boulderwelt/)
<!-- ha-marketplace:exclude-end -->

Fetch Boulderwelt full utilization for Homeassistant

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-boulderwelt/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-boulderwelt/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-boulderwelt/](https://faserf.github.io/ha-boulderwelt/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-boulderwelt/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-boulderwelt/latest/boulderwelt.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-boulderwelt/releases)
<!-- ha-marketplace:exclude-end -->

Monitor the real-time occupancy of your favorite **Boulderwelt** hall directly in Home Assistant. Plan your next session when it's less crowded!

---

---

## ❤️ Support This Project

> I maintain this integration in my **free time alongside my regular job** — bug hunting, new features, and testing on real hardware. Test devices cost money, and every donation helps me stay independent and free up more time for open-source work.
>
> Donations are completely voluntary — but the more support I receive, the less I depend on other income sources and the more time I can realistically invest into these GitHub projects. 💪

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;

</div>

---

## 🔌 Recommended Hardware & Ecosystem Links

| Device / Service | Integration Use Case | Link |
| :--- | :--- | :--- |
| **Home Assistant Green & Offizielle Smart-Home-Hardware** | Empfohlene Hardware-Basis für lokale Home Assistant Integrationen | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-hardware) |
| **Home Assistant Connect ZBT-1 (Zigbee / Thread)** | Lokales Zigbee2MQTT, ZHA & Matter-over-Thread Funknetz | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-zigbee) |

---

## Features ✨

- **Live Occupancy**: Real-time percentage of hall utilization.
- **High Occupancy Alert**: Binary sensor indicating if the hall is currently "full" (>= 75%).
- **Multi-Location Support**: Configure multiple halls if you frequent different spots.
- **Configurable Updates**: Set your own scan interval (default: 5 minutes).
- **Native UI Configuration**: Fully supports Config Flow and Options Flow.
- **Device Support**: All entities are properly grouped under a single device per hall.

## Supported Locations 📍

- München Ost
- München Süd
- München West
- Hamburg
- Dortmund
- Frankfurt
- Karlsruhe
- Regensburg

---

<!-- ha-marketplace:exclude-start -->
## Installation 🛠️

### 1. Using Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace (fka HACS)** in your Home Assistant instance.
2. Click on **Integrations**.
3. Search for **"Boulderwelt"**.
4. Click **Download** and restart Home Assistant.

### 2. Manual Installation

1. Download the `boulderwelt.zip` from the latest [release](https://github.com/FaserF/ha-boulderwelt/releases/latest).
2. Extract the archive and copy the `custom_components/boulderwelt` directory into your Home Assistant's `custom_components` folder.
3. Restart Home Assistant.

---
<!-- ha-marketplace:exclude-end -->

## Configuration ⚙️

1. Navigate to **Settings** -> **Devices & Services**.
2. Click **Add Integration** in the bottom right.
3. Search for **"Boulderwelt"**.
4. Select your hall and set the desired update interval.

> [!TIP]
> You can change the update interval any time by clicking **Configure** on the integration card.

---

## Sensors & Entities 📊

| Entity | Type | Description |
| --- | --- | --- |
| `sensor.<hall>_occupancy` | Sensor | Current occupancy in % |
| `binary_sensor.<hall>_highly_occupied` | Binary Sensor | `on` if occupancy >= 75% (disabled by default) |

### Example Dashboard Card

```yaml
type: entities
entities:
  - entity: sensor.boulderwelt_muenchen_ost_occupancy
    name: München Ost Auslastung
  - entity: binary_sensor.boulderwelt_muenchen_ost_highly_occupied
    name: Viel los?
title: Boulderwelt 🧗
```

---

## Statistics & Daily Averages 📈

To track daily averages, you can use the built-in Home Assistant statistics platform. Add this to your `configuration.yaml`:

```yaml
sensor:
  - platform: statistics
    name: "Boulderwelt Daily Mean"
    entity_id: sensor.boulderwelt_muenchen_ost_occupancy
    state_characteristic: mean
    max_age:
      hours: 24
```

---

## Contributing 🤝

Contributions are welcome! If you find a bug or have a feature request, please open an [issue](https://github.com/FaserF/ha-boulderwelt/issues).

## Credits

- Data provided by [boulderwelt.de](https://www.boulderwelt.de/)
- Initial idea and API research by [@knorr3](https://github.com/knorr3)

---

*Disclaimer: This integration is not affiliated with, endorsed by, or supported by Boulderwelt. It uses public API endpoints provided by their website.*
<!-- readme:custom-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-boulderwelt** (or add `https://github.com/FaserF/ha-boulderwelt` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`boulderwelt`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://fabiseitz.de/sponsor.html](https://fabiseitz.de/sponsor.html)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-boulderwelt/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->
