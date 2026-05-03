# Home Assistant Automation Examples

Ready-to-use YAML automations for HomeEaze Air in Home Assistant.

| File | What it does |
|------|-------------|
| [co2_ventilation.yaml](co2_ventilation.yaml) | Alert and escalation when bedroom CO₂ rises above thresholds |
| [humidity_mould_risk.yaml](humidity_mould_risk.yaml) | Alert when bathroom or bedroom humidity reaches mould-risk levels |
| [morning_report.yaml](morning_report.yaml) | Daily summary notification of overnight air quality |
| [pm25_cooking_alert.yaml](pm25_cooking_alert.yaml) | Kitchen PM2.5 spike detection with cooker hood reminder |
| [smart_thermostat_co2.yaml](smart_thermostat_co2.yaml) | Reduce heating demand when CO₂ is high (ventilation-before-heat logic) |

## How to use

1. Copy the YAML into your Home Assistant `automations.yaml` or paste via the HA UI (Settings → Automations → New Automation → Edit as YAML).
2. Replace entity IDs (e.g. `sensor.homeeaze_bedroom_co2`) with your actual entity names.
3. Adjust thresholds to match your household.

All automations assume HomeEaze Air sensors are exposed via MQTT auto-discovery. See [MQTT docs](../../docs/mqtt/README.md).
