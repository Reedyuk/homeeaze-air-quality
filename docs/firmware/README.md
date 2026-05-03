# HomeEaze Air Firmware Notes

> **Status note:** these notes describe the current intended firmware architecture for an ESP32-based prototype platform. They are conceptual and pre-production rather than a frozen implementation spec.

## Architecture overview

The current firmware direction assumes an **ESP32-class MCU** running **FreeRTOS**. The design goal is to keep sensing, scoring, connectivity and storage decoupled so that poor Wi-Fi conditions do not stop measurement or buffering.

A practical task layout looks like this:

- **Sensor manager task** - polls CO₂, PM2.5, VOC, temperature and humidity on their own timing schedule
- **Scoring task** - computes IAQS, threshold state and alert transitions
- **MQTT client task** - handles publish queues, retained state and reconnect logic
- **Provisioning task** - captive portal state machine for first boot and recovery
- **OTA/update task** - signed firmware download, verification and rollback handling
- **Storage task** - buffers readings for local retry when connectivity is interrupted
- **LED/status task** - exposes clear user feedback without blocking primary measurement loops

## Sensor polling intervals

| Channel | Planned interval | Reason |
| --- | --- | --- |
| CO₂ | Every 30 seconds | Aligns with SCD4x-class measurement cadence and ventilation automation needs |
| PM2.5 | Every 10 seconds | Captures rapid cooking and smoke spikes |
| VOC | Every 10 seconds | Tracks fast indoor chemistry changes |
| Temperature | Every 30 seconds | Comfort metric with slower real-world variation |
| Humidity | Every 30 seconds | Sufficient for comfort and mould tracking |

## MQTT publish behaviour

Firmware should publish when:

- a metric changes by more than **2%** relative delta, or
- a threshold state changes, or
- the **60-second heartbeat** timer expires

This keeps dashboards current without flooding the broker.

## Wi-Fi provisioning

Current prototype provisioning assumes:

- **captive portal on first boot**
- local Wi-Fi SSID and credential capture
- retry and fallback to provisioning mode after repeated connection failure

**BLE provisioning is planned** for future revisions to reduce friction and improve mobile onboarding.

## OTA update process

OTA is designed around signed firmware with safe rollback.

1. Device checks local hub or approved update source.
2. Firmware manifest is validated.
3. Signed image is downloaded to inactive partition.
4. Integrity and signature checks complete before boot switch.
5. Device reboots into candidate firmware.
6. If boot health checks fail, rollback to last known-good image.

Updates should be triggerable via the app or hub, not only by remote cloud systems.

## Power management

- **Version 1:** mains-powered, always-on sensor designed for stable sampling and LAN availability
- **Planned future variant:** battery-optimised hardware for lower-duty-cycle use cases where feasible

The mainline product direction assumes always-on measurement because room air quality changes are most useful when captured continuously.

## LED status indicators

| LED state | Meaning |
| --- | --- |
| Solid blue | Connected and operating normally |
| Flashing blue | Provisioning mode |
| Red | Error condition |
| Green pulse | Reading published successfully |

## Boot sequence and initialisation order

A robust startup sequence is expected to follow this order:

1. Power rails and watchdog initialisation
2. Flash/config load
3. Sensor bus initialisation
4. Local self-test and sanity checks
5. Network stack start
6. MQTT or hub session establishment
7. First sensor sample and IAQS calculation
8. Status publish and LED transition to connected state

The aim is to fail clearly if a sensor is missing rather than silently publishing incomplete data.

## Local storage and offline buffering

If MQTT or upstream hub connectivity fails, HomeEaze is intended to buffer readings locally for **up to 24 hours in flash** and synchronise them once connectivity returns.

Design goals:

- avoid data loss during router or broker restarts
- protect flash endurance through batched writes
- mark delayed publishes so downstream systems know the readings are historical rather than live

## Security model

- **TLS 1.2** for cloud-bound traffic where cloud is enabled
- **JWT-based local API authentication** for hub/app access
- **Configurable MQTT authentication** with broker-side username/password or stronger local policy
- signed OTA images with rollback protection

The firmware direction is deliberately local-first: cloud services may add convenience, but the device should remain useful on the LAN even without them.
