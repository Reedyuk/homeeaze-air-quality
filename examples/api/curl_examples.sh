#!/usr/bin/env bash
set -euo pipefail

# HomeEaze Air REST API examples.
# Update BASE_URL and credentials for your local hub.

BASE_URL="http://192.168.1.50/api/v1"
EMAIL="owner@example.com"
PASSWORD="change-me"
TOKEN=""

# Obtain a bearer token.
curl -sS -X POST "$BASE_URL/auth/token"           -H 'Content-Type: application/json'           -d "{"email":"$EMAIL","password":"$PASSWORD","scope":"local"}"

# After authenticating, paste the access_token here.
TOKEN="paste-access-token-here"

# List all devices with room assignments.
curl -sS "$BASE_URL/devices"           -H "Authorization: Bearer $TOKEN"

# Get a single device with firmware, RSSI and uptime.
curl -sS "$BASE_URL/devices/heaq-bedroom-01"           -H "Authorization: Bearer $TOKEN"

# Get latest readings for one device.
curl -sS "$BASE_URL/devices/heaq-bedroom-01/readings"           -H "Authorization: Bearer $TOKEN"

# Get historical readings for one device.
curl -sS "$BASE_URL/devices/heaq-bedroom-01/readings/history?from=2025-05-01T00:00:00Z&to=2025-05-03T00:00:00Z&interval=15m"           -H "Authorization: Bearer $TOKEN"

# List all rooms with latest aggregate readings and IAQS score.
curl -sS "$BASE_URL/rooms"           -H "Authorization: Bearer $TOKEN"

# Get details for one room.
curl -sS "$BASE_URL/rooms/bedroom"           -H "Authorization: Bearer $TOKEN"

# Get latest room readings.
curl -sS "$BASE_URL/rooms/bedroom/readings"           -H "Authorization: Bearer $TOKEN"

# Get the home-wide IAQS score breakdown.
curl -sS "$BASE_URL/home/score"           -H "Authorization: Bearer $TOKEN"

# List active and recent alerts.
curl -sS "$BASE_URL/alerts"           -H "Authorization: Bearer $TOKEN"

# Acknowledge an alert.
curl -sS -X POST "$BASE_URL/alerts/alt-20250503-001/acknowledge"           -H "Authorization: Bearer $TOKEN"

# Export seven days of data as CSV.
curl -sS "$BASE_URL/export?format=csv&from=2025-04-26T00:00:00Z&to=2025-05-03T00:00:00Z&rooms=bedroom,kitchen"           -H "Authorization: Bearer $TOKEN"

# Export JSON instead of CSV.
curl -sS "$BASE_URL/export?format=json&from=2025-04-26T00:00:00Z&to=2025-05-03T00:00:00Z&rooms=bedroom,kitchen"           -H "Authorization: Bearer $TOKEN"

# Trigger a fresh-air CO₂ calibration.
curl -sS -X POST "$BASE_URL/devices/heaq-bedroom-01/calibrate"           -H "Authorization: Bearer $TOKEN"           -H 'Content-Type: application/json'           -d '{"reference_ppm":415,"reason":"fresh_air_recalibration"}'
