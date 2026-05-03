# HomeEaze Air REST API

The HomeEaze Air hub exposes a **local-first REST API** for device management, room-level readings, alerts, data export and calibration.

- **Base URL:** `http://<hub-ip>/api/v1`
- **Authentication:** Bearer token
- **Rate limit:** 60 requests per minute per token
- **Transport note:** local LAN access is the primary mode; HTTPS for remote or cloud-assisted access is a later deployment concern

> **Status note:** endpoint names and object shapes below describe the intended prototype API contract. Final field names may expand before production, but backwards-compatible evolution is the goal.

## Authentication

Obtain a bearer token with `POST /api/v1/auth/token` and present it as `Authorization: Bearer <token>` on subsequent requests.

### `POST /auth/token`

**Request**

```json
{
  "email": "owner@example.com",
  "password": "correct-horse-battery-staple",
  "scope": "local"
}
```

**Response - 200 OK**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.local-token",
  "token_type": "Bearer",
  "expires_in": 3600,
  "issued_at": "2025-05-03T08:30:00Z"
}
```

## Common object shapes

### Sensor reading object

Every device or room reading payload uses the same sensor shape:

```json
{
  "co2_ppm": 812,
  "pm25_ugm3": 11.4,
  "voc_index": 92,
  "temperature_c": 20.8,
  "humidity_pct": 48.2,
  "aqi_iaqs": 71,
  "timestamp": "2025-05-03T08:29:41Z"
}
```

### Error object

```json
{
  "error": "validation_error",
  "code": "INVALID_INTERVAL",
  "message": "interval must be one of 1m, 5m, 15m, 1h"
}
```

## Endpoints

### `GET /devices`

Returns all registered devices with room assignments and connectivity state.

**Response - 200 OK**

```json
{
  "devices": [
    {
      "id": "heaq-bedroom-01",
      "name": "Bedroom Sensor",
      "room_id": "bedroom",
      "room_name": "Main Bedroom",
      "firmware_version": "0.9.0-proto",
      "rssi_dbm": -57,
      "uptime_seconds": 86422,
      "last_seen_at": "2025-05-03T08:29:41Z",
      "connectivity": "online"
    },
    {
      "id": "heaq-kitchen-01",
      "name": "Kitchen Sensor",
      "room_id": "kitchen",
      "room_name": "Kitchen",
      "firmware_version": "0.9.0-proto",
      "rssi_dbm": -63,
      "uptime_seconds": 53001,
      "last_seen_at": "2025-05-03T08:29:39Z",
      "connectivity": "online"
    }
  ]
}
```

### `GET /devices/{device_id}`

Returns detailed metadata for one device.

**Response - 200 OK**

```json
{
  "id": "heaq-bedroom-01",
  "name": "Bedroom Sensor",
  "room_id": "bedroom",
  "room_name": "Main Bedroom",
  "hardware_revision": "proto-wifi-r2",
  "firmware_version": "0.9.0-proto",
  "rssi_dbm": -57,
  "uptime_seconds": 86422,
  "ip_address": "192.168.1.44",
  "last_seen_at": "2025-05-03T08:29:41Z",
  "connectivity": "online",
  "calibration": {
    "co2_abc_enabled": true,
    "pm25_humidity_compensation": true,
    "voc_burn_in_complete": true
  }
}
```

### `GET /devices/{device_id}/readings`

Returns the latest reading set from one device.

**Response - 200 OK**

```json
{
  "device_id": "heaq-bedroom-01",
  "room_id": "bedroom",
  "readings": {
    "co2_ppm": 812,
    "pm25_ugm3": 11.4,
    "voc_index": 92,
    "temperature_c": 20.8,
    "humidity_pct": 48.2,
    "aqi_iaqs": 71,
    "timestamp": "2025-05-03T08:29:41Z"
  }
}
```

### `GET /devices/{device_id}/readings/history?from=&to=&interval=`

Returns historical readings for a device. Common `interval` values are `1m`, `5m`, `15m` and `1h`.

**Response - 200 OK**

```json
{
  "device_id": "heaq-bedroom-01",
  "from": "2025-05-02T22:00:00Z",
  "to": "2025-05-03T08:00:00Z",
  "interval": "15m",
  "readings": [
    {
      "co2_ppm": 742,
      "pm25_ugm3": 6.1,
      "voc_index": 64,
      "temperature_c": 19.6,
      "humidity_pct": 50.4,
      "aqi_iaqs": 58,
      "timestamp": "2025-05-02T22:00:00Z"
    },
    {
      "co2_ppm": 1189,
      "pm25_ugm3": 7.0,
      "voc_index": 71,
      "temperature_c": 19.1,
      "humidity_pct": 54.8,
      "aqi_iaqs": 96,
      "timestamp": "2025-05-03T02:00:00Z"
    },
    {
      "co2_ppm": 1544,
      "pm25_ugm3": 8.6,
      "voc_index": 77,
      "temperature_c": 18.8,
      "humidity_pct": 56.3,
      "aqi_iaqs": 128,
      "timestamp": "2025-05-03T06:00:00Z"
    }
  ]
}
```

### `GET /rooms`

Returns all rooms with the latest aggregate readings and IAQS score.

**Response - 200 OK**

```json
{
  "rooms": [
    {
      "id": "bedroom",
      "name": "Main Bedroom",
      "device_ids": ["heaq-bedroom-01"],
      "aqi_iaqs": 71,
      "latest_readings": {
        "co2_ppm": 812,
        "pm25_ugm3": 11.4,
        "voc_index": 92,
        "temperature_c": 20.8,
        "humidity_pct": 48.2,
        "aqi_iaqs": 71,
        "timestamp": "2025-05-03T08:29:41Z"
      },
      "alert_state": "normal"
    },
    {
      "id": "kitchen",
      "name": "Kitchen",
      "device_ids": ["heaq-kitchen-01"],
      "aqi_iaqs": 134,
      "latest_readings": {
        "co2_ppm": 694,
        "pm25_ugm3": 42.7,
        "voc_index": 121,
        "temperature_c": 22.4,
        "humidity_pct": 52.8,
        "aqi_iaqs": 134,
        "timestamp": "2025-05-03T08:29:39Z"
      },
      "alert_state": "elevated"
    }
  ]
}
```

### `GET /rooms/{room_id}`

Returns a single room with current status and device membership.

**Response - 200 OK**

```json
{
  "id": "bedroom",
  "name": "Main Bedroom",
  "device_ids": ["heaq-bedroom-01"],
  "aqi_iaqs": 71,
  "occupancy_hint": "sleeping_area",
  "latest_readings": {
    "co2_ppm": 812,
    "pm25_ugm3": 11.4,
    "voc_index": 92,
    "temperature_c": 20.8,
    "humidity_pct": 48.2,
    "aqi_iaqs": 71,
    "timestamp": "2025-05-03T08:29:41Z"
  },
  "alert_state": "normal",
  "updated_at": "2025-05-03T08:29:41Z"
}
```

### `GET /rooms/{room_id}/readings`

Returns the latest room readings using the same shape as device readings.

**Response - 200 OK**

```json
{
  "room_id": "bedroom",
  "readings": {
    "co2_ppm": 812,
    "pm25_ugm3": 11.4,
    "voc_index": 92,
    "temperature_c": 20.8,
    "humidity_pct": 48.2,
    "aqi_iaqs": 71,
    "timestamp": "2025-05-03T08:29:41Z"
  }
}
```

### `GET /home/score`

Returns the home-wide IAQS score and contributing room breakdown.

**Response - 200 OK**

```json
{
  "aqi_iaqs": 98,
  "calculated_at": "2025-05-03T08:30:00Z",
  "rooms": [
    {
      "room_id": "bedroom",
      "room_name": "Main Bedroom",
      "aqi_iaqs": 71,
      "dominant_factor": "co2"
    },
    {
      "room_id": "kitchen",
      "room_name": "Kitchen",
      "aqi_iaqs": 134,
      "dominant_factor": "pm25"
    }
  ],
  "breakdown": {
    "co2_weight": 0.35,
    "pm25_weight": 0.35,
    "voc_weight": 0.15,
    "temperature_weight": 0.075,
    "humidity_weight": 0.075
  }
}
```

### `GET /alerts`

Returns active and recent alerts across the home.

**Response - 200 OK**

```json
{
  "alerts": [
    {
      "id": "alt-20250503-001",
      "status": "active",
      "severity": "warning",
      "type": "pm25_high",
      "room_id": "kitchen",
      "device_id": "heaq-kitchen-01",
      "message": "Kitchen PM2.5 exceeds 35 μg/m³. Consider running the cooker hood.",
      "created_at": "2025-05-03T08:26:01Z",
      "acknowledged_at": null
    },
    {
      "id": "alt-20250503-000",
      "status": "acknowledged",
      "severity": "info",
      "type": "co2_recovered",
      "room_id": "bedroom",
      "device_id": "heaq-bedroom-01",
      "message": "Bedroom CO₂ has returned below 800 ppm.",
      "created_at": "2025-05-03T07:05:00Z",
      "acknowledged_at": "2025-05-03T07:05:42Z"
    }
  ]
}
```

### `POST /alerts/{alert_id}/acknowledge`

Acknowledges an alert without deleting it from history.

**Response - 200 OK**

```json
{
  "id": "alt-20250503-001",
  "status": "acknowledged",
  "acknowledged_at": "2025-05-03T08:31:12Z"
}
```

### `GET /export?format=csv|json&from=&to=&rooms=`

Exports bulk history in CSV or JSON.

**CSV response - 200 OK**

```text
timestamp,device_id,room,co2_ppm,pm25_ugm3,voc_index,temperature_c,humidity_pct,aqi_iaqs,timezone_offset
2025-05-03T08:00:00Z,heaq-bedroom-01,bedroom,780,8.4,68,20.1,49.3,63,+01:00
2025-05-03T08:00:00Z,heaq-kitchen-01,kitchen,690,31.2,108,22.2,51.8,118,+01:00
```

**JSON response - 200 OK**

```json
{
  "meta": {
    "format": "json",
    "from": "2025-05-01T00:00:00Z",
    "to": "2025-05-03T00:00:00Z",
    "rooms": ["bedroom", "kitchen"],
    "generated_at": "2025-05-03T08:31:12Z"
  },
  "readings": [
    {
      "timestamp": "2025-05-03T08:00:00Z",
      "device_id": "heaq-bedroom-01",
      "room": "bedroom",
      "co2_ppm": 780,
      "pm25_ugm3": 8.4,
      "voc_index": 68,
      "temperature_c": 20.1,
      "humidity_pct": 49.3,
      "aqi_iaqs": 63
    }
  ],
  "alerts": [
    {
      "id": "alt-20250503-001",
      "type": "pm25_high",
      "severity": "warning",
      "room_id": "kitchen",
      "created_at": "2025-05-03T08:26:01Z"
    }
  ]
}
```

### `POST /devices/{device_id}/calibrate`

Triggers a forced calibration workflow. For CO₂ this supports fresh-air forced recalibration with a reference value.

**Request**

```json
{
  "reference_ppm": 415,
  "reason": "fresh_air_recalibration"
}
```

**Response - 202 Accepted**

```json
{
  "device_id": "heaq-bedroom-01",
  "status": "queued",
  "requested_at": "2025-05-03T08:32:10Z",
  "reference_ppm": 415,
  "job_id": "cal-20250503-heaq-bedroom-01"
}
```

## Rate limiting

HomeEaze applies a default limit of **60 requests per minute per bearer token**. Clients should:

- reuse tokens until expiry
- prefer history endpoints over aggressive polling
- respect `429 Too Many Requests` responses and back off for at least 60 seconds

Example rate-limit response:

```json
{
  "error": "rate_limited",
  "code": "RATE_LIMIT_EXCEEDED",
  "message": "Request quota exceeded for this token. Retry after 60 seconds."
}
```

## Typical errors

- `401 unauthorized` - bearer token missing or expired
- `404 not_found` - device, room or alert ID does not exist
- `422 validation_error` - invalid query parameters or calibration payload
- `429 rate_limited` - too many requests for the current token

See also:

- [`examples/python_client.py`](examples/python_client.py)
- [`examples/curl_examples.sh`](examples/curl_examples.sh)
