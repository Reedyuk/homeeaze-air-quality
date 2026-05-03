# HomeEaze Air MQTT Integration

HomeEaze Air uses MQTT as the primary local pub/sub layer for room telemetry, alerts, commands and Home Assistant discovery.

> **Status note:** MQTT over Wi-Fi describes the current prototype target. Thread/Matter transport is planned for future hardware, but the MQTT contract remains important for local-first interoperability.

## Broker configuration

| Setting | Value |
| --- | --- |
| Host | Your local broker hostname or IP, for example `192.168.1.10` |
| Port | `1883` for plain MQTT, `8883` for MQTT over TLS |
| Authentication | Username/password supported; client certificates optional where broker supports them |
| Compatibility target | Mosquitto, EMQX and standards-compliant MQTT 3.1.1/5 brokers |
| Discovery mode | Home Assistant auto-discovery via retained config topics |

Example client parameters:

```yaml
broker:
  host: 192.168.1.10
  port: 1883
  username: homeeaze
  password: strong-local-password
  tls: false
  keepalive: 60
```

## Topic schema

| Topic | Payload | Notes |
| --- | --- | --- |
| `homeeaze/{device_id}/sensor/co2` | float, ppm | Example: `812` |
| `homeeaze/{device_id}/sensor/pm25` | float, μg/m³ | Example: `11.4` |
| `homeeaze/{device_id}/sensor/voc` | int, index 0-500 | Example: `92` |
| `homeeaze/{device_id}/sensor/temperature` | float, °C | Example: `20.8` |
| `homeeaze/{device_id}/sensor/humidity` | float, %RH | Example: `48.2` |
| `homeeaze/{device_id}/sensor/aqi` | int, IAQS score 0-500 | Higher value indicates poorer indoor air quality |
| `homeeaze/{device_id}/status` | JSON | Device online/offline, RSSI, firmware and uptime |
| `homeeaze/{device_id}/alert` | JSON | Alert type, severity and message |
| `homeeaze/{device_id}/calibrate/set` | JSON command | Command topic for forced recalibration |
| `homeassistant/sensor/{device_id}_{metric}/config` | JSON | Home Assistant MQTT auto-discovery |

## Payload formats

Sensor topics publish a single numeric value as the message body.

```text
Topic: homeeaze/heaq-bedroom-01/sensor/co2
Payload: 812
```

```text
Topic: homeeaze/heaq-bedroom-01/sensor/pm25
Payload: 11.4
```

### Device status payload

```json
{
  "state": "online",
  "rssi_dbm": -57,
  "firmware_version": "0.9.0-proto",
  "uptime_seconds": 86422,
  "ip_address": "192.168.1.44",
  "last_seen_at": "2025-05-03T08:29:41Z"
}
```

### Alert payload

```json
{
  "type": "pm25_high",
  "severity": "warning",
  "room_id": "kitchen",
  "message": "Kitchen PM2.5 exceeds 35 μg/m³. Consider running the cooker hood.",
  "created_at": "2025-05-03T08:26:01Z"
}
```

### Calibration command payload

```json
{
  "sensor": "co2",
  "mode": "forced_recalibration",
  "reference_ppm": 415,
  "requested_by": "api",
  "requested_at": "2025-05-03T08:32:10Z"
}
```

## QoS and retain policy

| Message class | QoS | Retained |
| --- | --- | --- |
| Sensor data | 0 | Yes |
| Alerts | 1 | No |
| Commands | 1 | No |
| Home Assistant discovery config | 1 | Yes |
| Device status | 1 | Yes |

Retained sensor messages make dashboards and automations immediately useful after broker restart. Alerts are intentionally **not retained** to avoid replaying stale alarms.

## Home Assistant MQTT auto-discovery

HomeEaze publishes one discovery config topic per entity. Each config payload includes a shared `device` block so Home Assistant groups all metrics under a single room sensor node.

### CO₂ sensor

```json
{
  "name": "Bedroom CO₂",
  "unique_id": "heaq-bedroom-01_co2",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/co2",
  "device_class": "carbon_dioxide",
  "unit_of_measurement": "ppm",
  "state_class": "measurement",
  "suggested_display_precision": 0,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

### PM2.5 sensor

```json
{
  "name": "Bedroom PM2.5",
  "unique_id": "heaq-bedroom-01_pm25",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/pm25",
  "device_class": "pm25",
  "unit_of_measurement": "μg/m³",
  "state_class": "measurement",
  "suggested_display_precision": 1,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

### VOC index sensor

```json
{
  "name": "Bedroom VOC Index",
  "unique_id": "heaq-bedroom-01_voc",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/voc",
  "icon": "mdi:chemical-weapon",
  "unit_of_measurement": "index",
  "state_class": "measurement",
  "suggested_display_precision": 0,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

### Temperature sensor

```json
{
  "name": "Bedroom Temperature",
  "unique_id": "heaq-bedroom-01_temperature",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/temperature",
  "device_class": "temperature",
  "unit_of_measurement": "°C",
  "state_class": "measurement",
  "suggested_display_precision": 1,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

### Humidity sensor

```json
{
  "name": "Bedroom Humidity",
  "unique_id": "heaq-bedroom-01_humidity",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/humidity",
  "device_class": "humidity",
  "unit_of_measurement": "%",
  "state_class": "measurement",
  "suggested_display_precision": 1,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

### IAQS score sensor

```json
{
  "name": "Bedroom IAQS",
  "unique_id": "heaq-bedroom-01_aqi",
  "state_topic": "homeeaze/heaq-bedroom-01/sensor/aqi",
  "icon": "mdi:air-filter",
  "unit_of_measurement": "IAQS",
  "state_class": "measurement",
  "suggested_display_precision": 0,
  "device": {
    "identifiers": ["heaq-bedroom-01"],
    "name": "HomeEaze Bedroom Sensor",
    "manufacturer": "HomeEaze",
    "model": "Air Quality Room Sensor Prototype",
    "sw_version": "0.9.0-proto"
  }
}
```

A machine-readable full example is included in [`examples/ha_discovery.json`](examples/ha_discovery.json).

## Example Mosquitto configuration

```conf
listener 1883
allow_anonymous false
password_file /etc/mosquitto/passwd
persistence true
persistence_location /var/lib/mosquitto/

listener 8883
cafile /etc/mosquitto/certs/ca.crt
certfile /etc/mosquitto/certs/server.crt
keyfile /etc/mosquitto/certs/server.key
require_certificate false
allow_anonymous false
password_file /etc/mosquitto/passwd
```

Recommended access pattern:

- give HomeEaze a broker user with publish rights to `homeeaze/#` and `homeassistant/#`
- give dashboards or automation services read-only access where possible
- use TLS on `8883` whenever broker traffic leaves a trusted LAN segment

## Example Node-RED flow description

A practical Node-RED automation for kitchen PM2.5 looks like this:

1. **MQTT in** node subscribes to `homeeaze/+/sensor/pm25`.
2. **Switch** node routes only kitchen topics or a named kitchen device ID.
3. **Range / function** node checks thresholds, for example `>35` for ventilation advice and `>100` for urgent action.
4. **Change** node enriches the payload with room name and alert severity.
5. **Notification** node sends a mobile or dashboard alert.
6. Optional **MQTT out** node republishes a derived alert to `homeeaze/{device_id}/alert` or a home-automation topic.

The same pattern works for bedroom CO₂ or bathroom humidity: subscribe, classify, then drive notifications or actuator logic locally.
