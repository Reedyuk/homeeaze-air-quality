# Sensor Selection Notes

This document explains the sensor technology choices in HomeEaze Air and the reasoning behind them.

## CO₂ — NDIR, Sensirion SCD4x class

**Technology:** Non-dispersive infrared (NDIR)  
**Target accuracy:** ±50 ppm + 3% of reading  
**Range:** 400–5,000 ppm

NDIR measures actual infrared absorption by CO₂ molecules. It is the established gold standard for accurate indoor CO₂ measurement. The SCD40 and SCD41 represent a well-characterised family of NDIR sensors in a compact package with on-chip temperature and humidity compensation.

The key reason NDIR is preferred over eCO₂ (estimated from VOC signals) is that eCO₂ is an inference, not a measurement. It can be wrong by hundreds of ppm and does not capture CO₂ accumulation that is not accompanied by a VOC signal — which is the normal overnight bedroom case.

**Calibration notes:** NDIR sensors benefit from automatic baseline correction (ABC). ABC assumes the sensor will see near-outdoor CO₂ (~420 ppm) at least once per calibration window (typically 7 days). Sensors that never leave a sealed environment may drift. Forced recalibration (FRC) via the API is available for users who need it.

## PM2.5 — Laser optical particle counter

**Technology:** 650 nm laser scattering  
**Target accuracy:** ±10 μg/m³ below 100 μg/m³  
**Range:** 0–500 μg/m³

Laser particle counters measure light scattering from particles passing through the beam. The PM2.5 channel captures particles between approximately 0.3 and 2.5 μm. Readings are averaged over 10-second windows.

Key limitations to document:
- High humidity (>85% RH) can cause particle hygroscopic growth, making readings higher than the dry mass equivalent
- Sensor intake should be kept clear of dust build-up — recommend cleaning every 6 months
- Outdoor PM calibration factors (mass conversion from particle count) are derived from standard ambient aerosol; kitchen aerosol (oil droplets) has different optical properties and the relationship is approximate

## VOC — Metal oxide semiconductor (MOX)

**Technology:** MOX with on-chip baseline and temperature compensation  
**Output:** Relative index (0–500), not absolute concentration  

MOX sensors detect a broad range of volatile organic compounds by measuring resistance changes on a heated metal oxide surface. They are well-suited to detecting events (cleaning products, fresh paint, gas events) but cannot give absolute concentrations of specific compounds.

The relative index is useful for:
- Detecting rapid spikes
- Triggering automation on unusual events
- Trending background VOC over time

It is not reliable for comparing absolute VOC levels between sensors or against health standards that quote concentrations of specific compounds (e.g. TVOC in μg/m³). Communicate this clearly in documentation and UI.

**Burn-in:** MOX sensors require 48–72 hours of continuous operation before baseline stabilises.

## Temperature — Integrated digital thermistor

**Target accuracy:** ±0.3°C  
**Range:** –10 to 60°C  

The temperature sensor is co-located with the humidity sensor in an integrated digital package. Self-heating from the enclosure and the MOX sensor can affect readings if the PCB layout is not managed. Calibration offsets per unit are stored in firmware and applied at the API layer.

## Humidity — Capacitive polymer RH sensor

**Target accuracy:** ±2% RH  
**Range:** 0–100% RH  

Capacitive polymer humidity sensors are the standard choice for indoor comfort monitoring. They are cross-compensated with the temperature reading to flag implausible combinations (e.g. very high humidity at low temperature in a heated room, which may suggest sensor contamination).
