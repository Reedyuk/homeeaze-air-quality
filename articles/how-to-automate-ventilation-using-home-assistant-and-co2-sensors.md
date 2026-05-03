# How to Automate Ventilation Using Home Assistant and CO₂ Sensors

CO₂ is one of the most practical indoor air signals to automate. It responds directly to occupancy, it rises clearly in under-ventilated rooms and it maps neatly to actions people already understand: open a window, use a trickle vent, run MVHR boost or simply stop heating a sealed room without fresh air.

HomeEaze Air is built for this kind of local, room-specific automation. In a UK or EU home without central HVAC, a bedroom or living room can become stuffy without the rest of the property showing the same problem. A CO₂-driven automation fixes that by acting on the room that actually needs ventilation.

## Why CO₂ is a strong automation signal

CO₂ is not the whole story of indoor air, but it is an excellent ventilation proxy. If CO₂ is climbing, the room is not exchanging enough air for the number of people in it. That makes it ideal for threshold-based automations because the action is obvious and explainable.

A simple ladder works well:

- **below 800 ppm**: well ventilated
- **800-1,000 ppm**: keep an eye on it
- **above 1,000 ppm**: prompt for ventilation
- **above 1,500 ppm**: urgent action

## Step 1: expose HomeEaze Air in Home Assistant

HomeEaze can reach Home Assistant through MQTT auto-discovery or a native integration path. For MQTT, each room sensor publishes to topics such as:

- `homeeaze/heaq-bedroom-01/sensor/co2`
- `homeassistant/sensor/heaq-bedroom-01_co2/config`

Once discovery is enabled, Home Assistant will create entities such as:

- `sensor.homeeaze_bedroom_co2`
- `sensor.homeeaze_bedroom_iaqs`
- `sensor.homeeaze_bedroom_alert_state`

That is enough to start writing automations.

## Step 2: decide the room-specific threshold

A bedroom, living room and office often deserve different thresholds because occupancy and usage differ.

- **Bedroom:** 1,000 ppm warning, 1,500 ppm urgent is a sensible starting point.
- **Office:** lower warnings can be useful if concentration and comfort matter during work.
- **Living room:** 900 or 1,000 ppm often works well when several people are present.

The important thing is not finding a magic universal number. It is choosing a threshold that matches the room and then using recovery alerts so people learn what works.

## Step 3: write the Home Assistant automation

A basic bedroom ventilation automation can be very simple:

```yaml
- id: homeeaze_bedroom_co2_warning
  alias: HomeEaze Bedroom CO₂ Ventilation Prompt
  trigger:
    - platform: numeric_state
      entity_id: sensor.homeeaze_bedroom_co2
      above: 1000
  action:
    - service: notify.notify
      data:
        title: HomeEaze air alert
        message: Open bedroom window. Bedroom CO₂ is above 1000 ppm.
```

That alone gives you a useful local-first prompt. But the best automations add escalation and recovery:

```yaml
- id: homeeaze_bedroom_co2_urgent
  alias: HomeEaze Bedroom CO₂ Urgent Alert
  trigger:
    - platform: numeric_state
      entity_id: sensor.homeeaze_bedroom_co2
      above: 1500
  action:
    - service: notify.notify
      data:
        title: HomeEaze urgent CO₂ alert
        message: Bedroom CO₂ is above 1500 ppm. Ventilate now.

- id: homeeaze_bedroom_co2_recovered
  alias: HomeEaze Bedroom CO₂ Recovery Message
  trigger:
    - platform: numeric_state
      entity_id: sensor.homeeaze_bedroom_co2
      below: 800
  action:
    - service: notify.notify
      data:
        title: HomeEaze air update
        message: Air quality restored. Bedroom CO₂ is back below 800 ppm.
```

The recovery message matters. It tells the household that opening the window worked and prevents ventilation from feeling like guesswork.

## Step 4: add MQTT awareness if needed

If you prefer to work directly with MQTT, Home Assistant can subscribe to the same HomeEaze topics through MQTT sensors. That is useful for advanced users who want to manage every entity explicitly or enrich the payloads in Node-RED.

Minimal MQTT sensor example:

```yaml
mqtt:
  sensor:
    - name: Bedroom CO₂
      unique_id: homeeaze_bedroom_co2
      state_topic: homeeaze/heaq-bedroom-01/sensor/co2
      device_class: carbon_dioxide
      unit_of_measurement: ppm
```

In most cases, MQTT discovery is easier, but it is helpful to know the manual path exists.

## Step 5: integrate smart vents or trickle vents carefully

The safest first automation is a notification. Once that is working, some homes will want a physical action:

- open a motorised trickle vent
- boost MVHR
- unlock a louvre path between rooms
- lower heating demand until fresh air is introduced

HomeEaze examples keep this conservative because every house is different. A simple notification saying “increase fresh air intake or open trickle vent” is often better than a brittle actuator rule that only works in one setup.

## Step 6: keep it local and explainable

The best Home Assistant air automations are the ones occupants understand. “Bedroom CO₂ is above 1000 ppm, open the window” is far better than “score 87 detected”. The trigger, the room and the action are all obvious.

That is why HomeEaze Air uses raw sensor channels plus IAQS rather than hiding everything behind one opaque number. You can automate on the score if you want, but ventilation automations are usually strongest when they use the direct CO₂ reading.

## Final advice

Start with one room, one sensor and one clear threshold. Watch the behaviour for a week. Then add escalation, recovery and optional physical controls. In UK and EU homes, where there is no central HVAC smoothing everything out, room-by-room CO₂ automation is often the fastest way to make indoor air monitoring genuinely useful.
