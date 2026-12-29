import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.eonet_observer import load, total_events, wildfire_count, alert_fires, THRESHOLD_WILDFIRES, margin, count_by_category

def test_eonet_data_exists():
    data = load()
    assert "events" in data and len(data["events"]) >= 1

def test_eonet_total_events():
    assert total_events() >= 50

def test_eonet_wildfires_above_threshold():
    assert wildfire_count() >= THRESHOLD_WILDFIRES

def test_eonet_alert_fires():
    assert alert_fires() is True

def test_eonet_margin_positive():
    assert margin() >= 0

def test_eonet_categories():
    c = count_by_category()
    assert "Wildfires" in c

def test_eonet_threshold():
    assert THRESHOLD_WILDFIRES == 50
