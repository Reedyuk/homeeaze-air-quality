# HomeEaze Air Quality

![Build](https://img.shields.io/badge/build-docs%20repo-blue)
![Licence](https://img.shields.io/badge/licence-TBD-lightgrey)
![MQTT](https://img.shields.io/badge/MQTT-local--first-00A1E0)
![Home%20Assistant](https://img.shields.io/badge/Home%20Assistant-HACS-41BDF5)
![Matter](https://img.shields.io/badge/Matter-planned-6C47FF)

**Automation-first, multi-room air quality for UK and EU homes.**  
HomeEaze Air combines room-by-room 5-in-1 sensing, local-first control, MQTT, Home Assistant and an open REST API so households can understand, automate and export indoor air data without vendor lock-in.

> **Status note:** this repository documents the current product direction. Wi-Fi, MQTT, local API and Home Assistant support describe the current prototype target. Thread/Matter is planned for production hardware and remains subject to validation.

## Why HomeEaze Air exists

Most UK and EU homes do **not** have central HVAC. Air does not mix evenly across the whole property, so one monitor in a hallway or living room can miss the bedroom CO₂ spike, the kitchen PM2.5 burst or the bathroom humidity event that actually matters. HomeEaze Air is designed around that reality: **one room, one sensor, one automation surface**.

## Core features

| Capability | What it does | Status |
| --- | --- | --- |
| 5-in-1 sensing per room | Measures PM2.5, CO₂, VOC, temperature and humidity in every monitored room | Prototype target |
| Multi-room scoring | Builds room-level and home-wide IAQS views instead of a single whole-home average | Prototype target |
| Local-first operation | Core monitoring, scoring and automations run on the LAN; cloud is optional | Product principle |
| MQTT integration | Standard pub/sub topics, retained sensor values and Home Assistant auto-discovery | Prototype target |
| Home Assistant integration | Native HACS integration path plus YAML-based configuration | Prototype target |
| Open REST API | Full read/write API for readings, exports, alerts and calibration | Prototype target |
| Export without lock-in | CSV and JSON export for data portability | Prototype target |
| Calibration support | Factory calibration, ABC/FRC support and API-visible calibration history | Prototype target |
| Thread/Matter migration path | Dual-stack strategy for future production hardware | Planned |
| Subscription-free core | £49 per room target with no core subscription | Commercial target |

## Sensor specification summary

| Measurement | Technology | Accuracy target | Range | Notes |
| --- | --- | --- | --- | --- |
| CO₂ | NDIR, Sensirion SCD40-class | ±50 ppm + 3% of reading | 400-5,000 ppm | Current design target |
| PM2.5 | Laser particle counter | ±10 μg/m³ below 100 μg/m³ | 0-500 μg/m³ | Current design target |
| VOC | MOX with on-chip compensation | Relative index output | 0-500 index | Current design target |
| Temperature | Integrated digital temperature sensor | Standard indoor comfort accuracy target | Indoor ambient range | See detailed target in sensor docs |
| Humidity | Integrated capacitive RH sensor | Standard indoor comfort accuracy target | 0-100% RH | See detailed target in sensor docs |

Full sensor notes, technology rationale and placement guidance live in [`docs/sensors/README.md`](docs/sensors/README.md).

## Quick start

1. **Read the platform overview** in this README and the docs linked below.
2. **Choose an integration path**:
   - MQTT for brokers such as Mosquitto or EMQX
   - Home Assistant for dashboards, alerts and automations
   - REST API for apps, exports and custom workflows
3. **Provision room devices onto Wi-Fi** for the current prototype generation.
4. **Assign each device to a room** so HomeEaze can calculate room-level IAQS and alerting.
5. **Enable automations** such as bedroom CO₂ ventilation prompts, kitchen PM2.5 alerts and mould-risk warnings.
6. **Export data** in CSV or JSON whenever you need local analysis, backups or third-party integrations.

## Documentation index

### Reference docs
- [REST API](docs/api/README.md)
- [MQTT integration](docs/mqtt/README.md)
- [Sensor transparency and accuracy](docs/sensors/README.md)
- [Calibration approach](docs/calibration/README.md)
- [Data export formats](docs/export/README.md)
- [Automation examples](docs/automations/README.md)
- [Firmware notes](docs/firmware/README.md)
- [Thread/Matter roadmap](docs/roadmap/README.md)
- [UK and EU homes context](docs/uk-homes/README.md)

### Examples
- [Home Assistant automation YAML](examples/home-assistant/)
- [REST API examples (cURL + Python)](examples/api/)
- [MQTT payload examples](examples/mqtt/)

### Hardware
- [Sensor selection rationale](hardware/sensor-selection.md)
- [Calibration notes](hardware/calibration.md)

## Integration overview

### MQTT
HomeEaze publishes room sensor values over standard MQTT topics and supports retained state, alerts and command topics. The design is compatible with common local brokers including Mosquitto and EMQX. Home Assistant auto-discovery payloads are documented for every primary entity.

### Home Assistant
HomeEaze is designed to fit naturally into Home Assistant. The product direction includes a native HACS integration path, while MQTT discovery and YAML examples make it usable immediately in local-first deployments. Key entities include all five sensor channels, an IAQS score and alert entities.

### REST API
The local API exposes authenticated endpoints for devices, rooms, history, alerts, export and calibration. The API is intended for dashboards, custom automations, analytics jobs and no-subscription local apps.

## Why multi-room matters in UK and EU homes

UK and EU homes often rely on **room-by-room ventilation** rather than forced-air circulation. That means pollutants can build differently in each room:

- **Bedrooms:** CO₂ climbs overnight in sealed rooms.
- **Kitchens:** frying, grilling and gas cooking create intense PM2.5 spikes.
- **Bathrooms:** humidity and VOC events are short, sharp and highly local.
- **Offices and living rooms:** occupancy, cleaning products and furnishings change VOC load independently.

In airtight post-2016 homes, the problem becomes more obvious: energy efficiency improves, but stale air and particles remain indoors for longer unless residents deliberately ventilate. HomeEaze Air is built around those room-level differences.

## Roadmap summary

- **Phase 1 - Current direction:** Wi-Fi room sensors, local API, MQTT, Home Assistant, CSV/JSON export.
- **Phase 2 - Planned:** hardware with Thread radio, Matter device attestation and dual-stack Thread + Wi-Fi operation.
- **Phase 3 - Planned:** hub-led Thread border router support, Matter OTA and richer multi-platform smart-home support.

Thread/Matter items are planned and not yet final product commitments. See [`docs/roadmap/README.md`](docs/roadmap/README.md) for detail.

## Contributing

Contributions are welcome, especially around:

- API clarity and examples
- MQTT and Home Assistant interoperability
- UK/EU air quality research and references
- Automation recipes and practical deployment notes
- Firmware architecture and calibration documentation

Please open an issue or pull request with focused changes and keep claims traceable to the documented product context.
