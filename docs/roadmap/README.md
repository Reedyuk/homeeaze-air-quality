# HomeEaze Air Thread / Matter Roadmap

> **Timeline note:** this roadmap is conceptual and pre-production. It describes the intended migration path rather than a guaranteed release schedule.

## Current state

HomeEaze Air currently targets:

- **Wi-Fi:** 802.11 b/g/n on 2.4 GHz
- **Telemetry:** MQTT over Wi-Fi
- **Control plane:** local REST API plus Home Assistant integration

This is the fastest route for early prototypes because it keeps tooling, provisioning and local integration straightforward.

## Why Thread and Matter matter

### Thread

Thread is attractive for a distributed room-sensor product because it offers:

- mesh networking between devices
- lower power operation than always-on Wi-Fi
- no single point of failure at the edge node level
- resilient local networking on 2.4 GHz 802.15.4, with deployment characteristics often compared to the practical resilience people want from sub-GHz systems

### Matter

Matter matters because it provides a common smart-home application layer that can work across:

- Apple Home
- Google Home
- Amazon Alexa
- Home Assistant

For HomeEaze, that means a clearer long-term path to universal interoperability without abandoning the local-first MQTT and REST foundations that early adopters already use.

## Migration plan

### Phase 1 - Current

- Wi-Fi room sensors
- MQTT over Wi-Fi
- full local API
- Home Assistant integration

### Phase 2 - Planned

- hardware revision with Thread-capable radio
- Matter device attestation
- dual-stack **Thread + Wi-Fi** operation during migration period
- continued MQTT and local API support where appropriate through the hub layer

### Phase 3 - Planned

- hub-level Thread border router support
- full Thread mesh operation for supported devices
- Matter OTA workflows
- broader direct ecosystem support through Matter clusters

## Matter sensor clusters of interest

The roadmap assumes implementation work around the following Matter-facing sensor capabilities:

- **AirQuality**
- **CarbonDioxideConcentrationMeasurement**
- **PM25ConcentrationMeasurement**
- **TotalVolatileOrganicCompoundsConcentrationMeasurement**
- **TemperatureMeasurement**
- **RelativeHumidityMeasurement**

## Backwards compatibility

Backwards compatibility is a design requirement, not an afterthought.

- Existing Wi-Fi units should continue to work with MQTT and the local API.
- Thread-enabled units are expected to remain usable in mixed environments.
- For non-Thread homes, Thread-capable hardware may also expose **Matter over Wi-Fi** where platform support makes that practical.

The aim is to prevent early adopters from being stranded when transport layers evolve.

## Practical product position

Wi-Fi remains the right first step for prototype velocity and immediate local integrations. Thread/Matter remains the right long-term direction for lower-power, standards-based smart-home deployment. HomeEaze intends to support both realities through a staged transition rather than a hard cut-over.
