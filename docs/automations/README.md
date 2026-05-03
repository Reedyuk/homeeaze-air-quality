# HomeEaze Air + Home Assistant Automations

HomeEaze Air is designed for **local-first automation**. The value of room-by-room sensing is not just seeing numbers on a dashboard; it is turning those numbers into useful prompts and actions at the exact moment they matter.

## Included examples

- [`home-assistant/co2_ventilation.yaml`](home-assistant/co2_ventilation.yaml) - bedroom CO₂ ventilation prompts
- [`home-assistant/pm25_cooking_alert.yaml`](home-assistant/pm25_cooking_alert.yaml) - kitchen PM2.5 cooking response
- [`home-assistant/humidity_mould_risk.yaml`](home-assistant/humidity_mould_risk.yaml) - bathroom mould-risk warning and overnight humidity tracking
- [`home-assistant/morning_report.yaml`](home-assistant/morning_report.yaml) - daily IAQS room summary at 07:30
- [`home-assistant/smart_thermostat_co2.yaml`](home-assistant/smart_thermostat_co2.yaml) - heating-mode fresh-air reminder when CO₂ climbs

## Key entities available in Home Assistant

Typical entity naming for one room looks like this:

- `sensor.homeeaze_bedroom_co2`
- `sensor.homeeaze_bedroom_pm25`
- `sensor.homeeaze_bedroom_voc`
- `sensor.homeeaze_bedroom_temperature`
- `sensor.homeeaze_bedroom_humidity`
- `sensor.homeeaze_bedroom_iaqs`
- `sensor.homeeaze_bedroom_alert_state`

Equivalent entities for kitchen, bathroom, office and living room follow the same naming pattern.

## Automation design principles

- **Act on the room that has the problem.** A bedroom CO₂ event should not be hidden by a healthy living room.
- **Use recovery notifications.** Closing the loop helps occupants understand which action worked.
- **Prefer simple local rules first.** A clear threshold and a clear prompt beat an opaque AI score.
- **Escalate by severity.** HomeEaze examples distinguish between early warnings and urgent action thresholds.

## Deployment notes

- The YAML files are written as ready-to-adapt examples for `automations.yaml` or Home Assistant packages.
- Entity IDs for notification services, lights, fans and covers may need renaming to match a specific home.
- Thresholds are chosen to be practical for UK and EU homes without central HVAC; they can be tuned per room.

## Example automation ideas beyond this repo

- Open window reminders based on outdoor temperature and indoor CO₂
- Dehumidifier control for box rooms and older solid-wall homes
- HVAC interlocks for homes with MVHR or decentralised fresh-air systems
- Air purifier boosting during cooking or outdoor smoke episodes

HomeEaze works best when these automations stay **local, explainable and room-specific**.
