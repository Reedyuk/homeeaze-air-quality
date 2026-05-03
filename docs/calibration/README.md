# HomeEaze Air Calibration Approach

Calibration is part of the product design, not an afterthought. HomeEaze Air is intended to ship **factory calibrated** and remain stable in normal residential use, while still exposing the tools needed for validation after transport, storage or unusual environmental history.

## Calibration philosophy

- Factory calibration should be sufficient for typical installation.
- Long-term stability matters more than constant manual tweaking.
- Users should only intervene where there is a clear reason to do so.
- Calibration history should be visible through the local API so the device never becomes a black box.

## CO₂ calibration

CO₂ is the main channel where field recalibration is useful.

### Factory zero-point

HomeEaze targets a factory zero-point aligned to **400 ppm outdoor baseline air**. That reference is a practical field starting point rather than a promise that every outdoor location will always read 400 ppm exactly.

### Automatic Baseline Correction (ABC)

The planned prototype behaviour includes **Automatic Baseline Correction** using a **7-day rolling window**. ABC assumes the sensor periodically sees relatively fresh air over that period. In homes that are ventilated daily, this helps compensate slow drift.

ABC is helpful, but it should not be treated as magic. Homes with continuously elevated indoor CO₂ and little fresh-air exposure may need a deliberate recalibration event instead.

### Forced Recalibration (FRC)

HomeEaze supports **forced recalibration** through the API:

- **Endpoint:** `POST /devices/{id}/calibrate`
- **Primary payload field:** `reference_ppm`

Example payload:

```json
{
  "reference_ppm": 415,
  "reason": "fresh_air_recalibration"
}
```

### When to use FRC

Use FRC if the device has:

- been stored for a long period before installation
- been shipped or handled through unusual temperature swings
- shown a persistent offset compared with credible fresh-air reference conditions

### Fresh-air calibration procedure

1. Take the unit outside or place it in clearly ventilated fresh air.
2. Leave it there for **10 minutes** to let the sensing chamber settle.
3. Trigger calibration from the app or via `POST /devices/{id}/calibrate`.
4. Use a realistic local outdoor reference value, typically around **415 ppm** rather than assuming a perfect textbook 400 ppm.
5. Verify that the reading stabilises after the calibration job completes.

## PM2.5 calibration

PM2.5 modules are intended to be **factory calibrated against reference instruments** before shipment.

### Humidity correction

Because aerosol optics change in very damp air, HomeEaze applies a firmware humidity correction when **relative humidity exceeds 85% RH**. This improves robustness in kitchens and bathrooms where water droplets would otherwise exaggerate the particle estimate.

### Field recalibration

No user field recalibration is expected for PM2.5 in normal use. If the particle channel behaves abnormally, replacement or service inspection is preferable to ad hoc user calibration.

## VOC calibration

VOC sensing uses a MOX device and therefore behaves differently from CO₂.

- Sensors self-initialise over an approximately **48-hour burn-in period**.
- Baseline tracking is built into the chip class targeted by HomeEaze, such as **SGP40-class** devices.
- Manual calibration is generally not required and is not expected to improve day-to-day domestic trend quality.

The important practice for VOC sensing is simply to allow the baseline to settle after first power-up.

## Temperature and humidity

Temperature and humidity channels are **factory calibrated** and expected to remain stable over the service life of the device under normal indoor use.

Good placement matters more than field calibration:

- avoid direct solar load
- avoid radiator plumes and appliance exhaust heat
- avoid condensation-prone surfaces

## Calibration log and audit trail

HomeEaze is designed to keep calibration transparent. Calibration history is intended to be accessible via:

- **API:** `GET /devices/{id}/calibration/history`
- room/device detail views in the local app
- service diagnostics for support workflows

A typical log entry would include:

- timestamp
- calibration type (`factory`, `abc`, `forced_recalibration`)
- reference value where applicable
- success/failure outcome
- firmware version at the time of calibration

The goal is simple: if a measurement changes because calibration changed, the owner should be able to see that.
