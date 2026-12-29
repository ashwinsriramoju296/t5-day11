"""Observation logic for Open-Meteo marine (Bahrain, Manama point)."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "marine_bahrain.json")
THRESHOLD_M = 1.0  # port weather-hold threshold, metres wave height


def load():
    with open(DATA_PATH) as f:
        return json.load(f)


def max_wave_height(data=None):
    data = data or load()
    hs = [x for x in data["hourly"]["wave_height"] if x is not None]
    return max(hs) if hs else 0.0


def sst_values(data=None):
    data = data or load()
    return [x for x in data["hourly"]["sea_surface_temperature"] if x is not None]


def alert_fires(data=None):
    return max_wave_height(data) >= THRESHOLD_M


def margin(data=None):
    return max_wave_height(data) - THRESHOLD_M
