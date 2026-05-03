# HomeEaze Air Data Export

HomeEaze Air is designed for **full data portability**. Core product value should never depend on locking households into a proprietary cloud or dashboard. By default, data stays local and can be exported in standard formats whenever the user chooses.

## Export overview

Supported export formats:

- **CSV** for spreadsheets, ad hoc analysis and bulk archive jobs
- **JSON** for apps, scripts, databases and automation pipelines

Export paths:

- **API:** `GET /export?format=csv&from=2024-01-01&to=2024-01-31&rooms=bedroom,kitchen`
- **App:** `Settings → Data → Export`

## CSV export

### Column schema

```text
timestamp,device_id,room,co2_ppm,pm25_ugm3,voc_index,temperature_c,humidity_pct,aqi_iaqs,timezone_offset
```

### Timezone handling

- `timestamp` is always exported in **UTC** using ISO 8601 format.
- `timezone_offset` records the local offset that applied at the time of export or reading presentation, for example `+00:00` or `+01:00`.
- This combination makes long-term analysis easier across daylight-saving transitions.

### Example rows

```csv
timestamp,device_id,room,co2_ppm,pm25_ugm3,voc_index,temperature_c,humidity_pct,aqi_iaqs,timezone_offset
2025-05-03T07:30:00Z,heaq-bedroom-01,bedroom,1452,7.8,75,19.0,55.1,122,+01:00
2025-05-03T07:30:00Z,heaq-kitchen-01,kitchen,702,12.5,89,21.4,50.0,71,+01:00
2025-05-03T07:30:00Z,heaq-bathroom-01,bathroom,640,9.4,83,22.3,78.2,118,+01:00
```

## JSON export

JSON export preserves metadata, readings and alert context in a richer structure.

### Object schema

```json
{
  "meta": {
    "format": "json",
    "from": "2025-05-01T00:00:00Z",
    "to": "2025-05-07T00:00:00Z",
    "rooms": ["bedroom", "kitchen"],
    "sensor_types": ["co2", "pm25", "voc", "temperature", "humidity"],
    "generated_at": "2025-05-07T08:00:00Z"
  },
  "readings": [],
  "alerts": []
}
```

### Example payload

```json
{
  "meta": {
    "format": "json",
    "from": "2025-05-01T00:00:00Z",
    "to": "2025-05-07T00:00:00Z",
    "rooms": ["bedroom", "kitchen"],
    "sensor_types": ["co2", "pm25", "voc", "temperature", "humidity"],
    "generated_at": "2025-05-07T08:00:00Z"
  },
  "readings": [
    {
      "timestamp": "2025-05-03T07:30:00Z",
      "device_id": "heaq-bedroom-01",
      "room": "bedroom",
      "co2_ppm": 1452,
      "pm25_ugm3": 7.8,
      "voc_index": 75,
      "temperature_c": 19.0,
      "humidity_pct": 55.1,
      "aqi_iaqs": 122
    }
  ],
  "alerts": [
    {
      "id": "alt-20250503-012",
      "type": "co2_high",
      "severity": "warning",
      "room_id": "bedroom",
      "created_at": "2025-05-03T06:40:00Z",
      "acknowledged_at": "2025-05-03T07:05:00Z"
    }
  ]
}
```

### Supported filters

JSON export supports filtering by:

- room name or room ID
- date range
- sensor type
- file format (`csv` or `json`)

## Bulk export via API or app

- **API** is best for automation, scheduled backups and integrations.
- **App** is best for one-off downloads by a household member.

Example API call:

```text
GET /export?format=csv&from=2024-01-01&to=2024-01-31&rooms=bedroom,kitchen
```

## Integration example: InfluxDB line protocol

A simple mapping for ingestion into InfluxDB could look like this:

```text
homeeaze_air,device_id=heaq-bedroom-01,room=bedroom co2_ppm=812,pm25_ugm3=11.4,voc_index=92,temperature_c=20.8,humidity_pct=48.2,aqi_iaqs=71 1746260981000000000
```

Recommended mapping guidance:

- use `device_id` and `room` as tags
- keep measurements numeric
- store UTC timestamps without local timezone conversion in the database layer

## Integration example: Google Sheets via Apps Script

```javascript
function importHomeEazeCsv() {
  const url = 'http://192.168.1.50/api/v1/export?format=csv&from=2025-05-01&to=2025-05-07&rooms=bedroom,kitchen';
  const token = 'paste-bearer-token-here';
  const response = UrlFetchApp.fetch(url, {
    headers: {
      Authorization: 'Bearer ' + token,
    },
    muteHttpExceptions: false,
  });

  const csv = Utilities.parseCsv(response.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('HomeEaze') || SpreadsheetApp.getActiveSpreadsheet().insertSheet('HomeEaze');
  sheet.clearContents();
  sheet.getRange(1, 1, csv.length, csv[0].length).setValues(csv);
}
```

## GDPR and privacy note

HomeEaze stores data **locally by default**. Cloud backup, where offered in future, is intended to be **opt-in** rather than mandatory. That means households can keep core environmental data on their own LAN, export it freely and manage retention in line with local privacy expectations.

In practical terms:

- there is no core-feature requirement to send data to a vendor cloud
- exports remain available even if a user never enables cloud backup
- privacy-sensitive household patterns, such as occupancy-derived CO₂ trends, remain under user control by default
