"""Example HomeEaze Air REST API client.

Features demonstrated:
- Authenticate and store a bearer token
- Fetch all rooms
- Trigger a CO₂ forced recalibration
- Export seven days of data to CSV
- Poll room readings every 60 seconds
"""

from __future__ import annotations

import datetime as dt
import os
import time
from pathlib import Path
from typing import Any

import requests


BASE_URL = os.getenv("HOMEEAZE_BASE_URL", "http://192.168.1.50/api/v1")
EMAIL = os.getenv("HOMEEAZE_EMAIL", "owner@example.com")
PASSWORD = os.getenv("HOMEEAZE_PASSWORD", "change-me")
EXPORT_PATH = Path(os.getenv("HOMEEAZE_EXPORT_PATH", "docs/api/examples/homeeaze_export_last_7_days.csv"))
CALIBRATION_REFERENCE_PPM = int(os.getenv("HOMEEAZE_CO2_REFERENCE_PPM", "415"))
POLL_INTERVAL_SECONDS = 60


class HomeEazeClient:
    def __init__(self, base_url: str, email: str, password: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.email = email
        self.password = password
        self.session = requests.Session()

    def authenticate(self) -> None:
        response = self.session.post(
            f"{self.base_url}/auth/token",
            json={"email": self.email, "password": self.password, "scope": "local"},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
        token = payload["access_token"]
        self.session.headers.update({"Authorization": f"Bearer {token}"})
        print("Authenticated successfully; bearer token loaded into session headers.")

    def get_rooms(self) -> list[dict[str, Any]]:
        response = self.session.get(f"{self.base_url}/rooms", timeout=10)
        response.raise_for_status()
        return response.json()["rooms"]

    def get_room_readings(self, room_id: str) -> dict[str, Any]:
        response = self.session.get(f"{self.base_url}/rooms/{room_id}/readings", timeout=10)
        response.raise_for_status()
        return response.json()["readings"]

    def export_last_7_days_to_csv(self, rooms: list[str]) -> Path:
        now = dt.datetime.now(dt.timezone.utc)
        start = now - dt.timedelta(days=7)
        EXPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

        response = self.session.get(
            f"{self.base_url}/export",
            params={
                "format": "csv",
                "from": start.isoformat().replace("+00:00", "Z"),
                "to": now.isoformat().replace("+00:00", "Z"),
                "rooms": ",".join(rooms),
            },
            timeout=60,
        )
        response.raise_for_status()
        EXPORT_PATH.write_bytes(response.content)
        print(f"Exported seven days of data to {EXPORT_PATH}")
        return EXPORT_PATH

    def trigger_co2_calibration(self, device_id: str, reference_ppm: int) -> dict[str, Any]:
        response = self.session.post(
            f"{self.base_url}/devices/{device_id}/calibrate",
            json={"reference_ppm": reference_ppm, "reason": "fresh_air_recalibration"},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
        print(
            "Calibration requested for",
            payload["device_id"],
            "job:",
            payload["job_id"],
            "reference:",
            payload["reference_ppm"],
        )
        return payload


def choose_device_id(rooms: list[dict[str, Any]]) -> str:
    explicit_device = os.getenv("HOMEEAZE_CALIBRATION_DEVICE_ID")
    if explicit_device:
        return explicit_device

    for room in rooms:
        device_ids = room.get("device_ids", [])
        if device_ids:
            return device_ids[0]

    raise RuntimeError("No devices available for calibration")


def poll_room_readings(client: HomeEazeClient, rooms: list[dict[str, Any]]) -> None:
    print(f"Polling {len(rooms)} room(s) every {POLL_INTERVAL_SECONDS} seconds. Press Ctrl+C to stop.")
    while True:
        print(f"\n[{dt.datetime.now().isoformat(timespec='seconds')}] Latest readings")
        for room in rooms:
            readings = client.get_room_readings(room["id"])
            print(
                f"- {room['name']}: "
                f"CO₂ {readings['co2_ppm']} ppm | "
                f"PM2.5 {readings['pm25_ugm3']} μg/m³ | "
                f"VOC {readings['voc_index']} | "
                f"Temp {readings['temperature_c']} °C | "
                f"RH {readings['humidity_pct']} % | "
                f"IAQS {readings['aqi_iaqs']}"
            )
        time.sleep(POLL_INTERVAL_SECONDS)


def main() -> None:
    client = HomeEazeClient(BASE_URL, EMAIL, PASSWORD)
    client.authenticate()

    rooms = client.get_rooms()
    print("Rooms discovered:")
    for room in rooms:
        print(f"- {room['name']} ({room['id']}) -> devices: {', '.join(room.get('device_ids', []))}")

    room_ids = [room["id"] for room in rooms]
    client.export_last_7_days_to_csv(room_ids)

    calibration_device_id = choose_device_id(rooms)
    client.trigger_co2_calibration(calibration_device_id, CALIBRATION_REFERENCE_PPM)

    poll_room_readings(client, rooms)


if __name__ == "__main__":
    main()
