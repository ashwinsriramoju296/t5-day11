"""Observation logic for NASA EONET open natural events."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "eonet_open.json")
THRESHOLD_WILDFIRES = 50  # open wildfires triggering supply-chain alert


def load():
    with open(DATA_PATH) as f:
        return json.load(f)


def events(data=None):
    data = data or load()
    return data["events"]


def count_by_category(data=None):
    from collections import Counter
    cats = [e["categories"][0]["title"] for e in events(data)]
    return dict(Counter(cats))


def wildfire_count(data=None):
    return count_by_category(data).get("Wildfires", 0)


def total_events(data=None):
    return len(events(data))


def alert_fires(data=None):
    return wildfire_count(data) >= THRESHOLD_WILDFIRES


def margin(data=None):
    return wildfire_count(data) - THRESHOLD_WILDFIRES
