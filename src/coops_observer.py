"""Observation logic for NOAA CO-OPS water level (The Battery, NYC)."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "coops_thebattery.json")
THRESHOLD_M = 2.0  # minor coastal flood threshold, metres above MLLW


def load():
    with open(DATA_PATH) as f:
        return json.load(f)


def latest_reading(data=None):
    data = data or load()
    row = data["data"][0]
    return row["t"], float(row["v"])


def alert_fires(data=None):
    _, v = latest_reading(data)
    return v >= THRESHOLD_M


def margin(data=None):
    _, v = latest_reading(data)
    return v - THRESHOLD_M
