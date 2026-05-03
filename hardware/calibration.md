# Calibration Notes

## Factory calibration

Each HomeEaze Air unit undergoes factory calibration before shipment:

- CO₂ baseline set using known reference gas or fresh outdoor air
- Temperature offset characterised in a controlled environment
- Humidity cross-check at known reference points
- VOC baseline initialised (48 h burn-in completed before shipment)
- PM2.5 zero and span checked

Calibration offsets are stored in the unit firmware and exposed via the calibration API endpoint (`GET /calibration/:deviceId`).

## CO₂ automatic baseline correction (ABC)

NDIR CO₂ sensors use automatic baseline correction to compensate for long-term drift. ABC tracks the minimum CO₂ reading over a rolling window (typically 7 days) and adjusts the baseline on the assumption that this minimum represents clean outdoor air (~415–425 ppm).

**ABC works well when:**
- the sensor is in a residential space that is regularly ventilated
- at least one room airing per day brings CO₂ close to outdoor levels

**ABC works poorly when:**
- the sensor is permanently in a sealed, high-occupancy space
- outdoor CO₂ at the installation site is significantly above 425 ppm (dense urban environments)

In these cases, use forced recalibration (FRC) via the API.

## Forced recalibration (FRC)

FRC sets the current CO₂ reading to a known reference value. This is appropriate when:

- the sensor has been in a permanently elevated environment and ABC has drifted
- you have a verified reference measurement (another calibrated sensor, or outdoor air as a proxy)

API endpoint: `POST /calibration/:deviceId/frc`  
Body: `{ "reference_co2_ppm": 420 }`

FRC should be performed in fresh outdoor air or in a well-ventilated room that has been airing for at least 30 minutes.

## Temperature offset

If a unit reads consistently high or low compared to a trusted reference, a temperature offset can be applied:

API endpoint: `PATCH /calibration/:deviceId`  
Body: `{ "temperature_offset_c": -1.5 }`

The offset is applied to all temperature-dependent calculations, including humidity correction.

## Calibration history

The API exposes a calibration history log per device:

`GET /calibration/:deviceId/history`

This returns a timestamped log of all calibration events (factory, ABC updates, FRC, offset changes). This is important for traceable data provenance if you export sensor history for analysis.

## Recommended recalibration schedule

| Sensor | Recommended interval | Method |
|--------|---------------------|--------|
| CO₂ | Annual or on drift detection | FRC in outdoor air |
| PM2.5 | No routine recalibration required; clean intake every 6 months | — |
| VOC | No routine recalibration; baseline auto-manages | ABC |
| Temperature | As needed if offset drift detected | Manual offset via API |
| Humidity | As needed | Cross-check with known reference |
