# MQTT Examples

Example payloads and topic patterns for HomeEaze Air MQTT integration.

## Topic structure

```
homeeaze/<device-id>/sensor/co2
homeeaze/<device-id>/sensor/pm25
homeeaze/<device-id>/sensor/voc
homeeaze/<device-id>/sensor/temperature
homeeaze/<device-id>/sensor/humidity
homeeaze/<device-id>/sensor/iaqs
homeeaze/<device-id>/state
homeeaze/alerts
homeeaze/hub/status
```

## Example payloads

### Individual sensor topic
```
Topic:   homeeaze/heaq-bedroom-01/sensor/co2
Payload: 1247
```

### Full room state topic
```json
{
  "device_id": "heaq-bedroom-01",
  "room": "bedroom",
  "timestamp": "2025-06-01T22:14:00Z",
  "co2": 1247,
  "pm25": 8,
  "voc": 0.18,
  "temperature": 19.4,
  "humidity": 52,
  "iaqs": 62,
  "alert_state": "warn"
}
```

### Alert event
```json
{
  "device_id": "heaq-bedroom-01",
  "room": "bedroom",
  "type": "co2_elevated",
  "level": "warn",
  "value": 1247,
  "threshold": 1000,
  "timestamp": "2025-06-01T22:14:00Z",
  "message": "Bedroom CO₂ is above 1000 ppm"
}
```

### Hub heartbeat
```json
{
  "hub_id": "homeeaze-hub-001",
  "firmware": "0.4.2",
  "uptime_s": 86400,
  "connected_devices": 4,
  "timestamp": "2025-06-01T22:14:00Z"
}
```

## Home Assistant auto-discovery

See the [ha_discovery.json](../../docs/mqtt/examples/ha_discovery.json) example for the full discovery config structure.

For full MQTT reference, see [docs/mqtt/README.md](../../docs/mqtt/README.md).
