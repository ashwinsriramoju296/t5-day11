import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.marine_bahrain_observer import load, max_wave_height, alert_fires, THRESHOLD_M, margin, sst_values

def test_marine_data_exists():
    data = load()
    assert "hourly" in data and len(data["hourly"]["time"]) == 24

def test_marine_max_wave():
    h = max_wave_height()
    assert 0.0 <= h < 1.0

def test_marine_alert_not_fires():
    assert alert_fires() is False

def test_marine_margin_negative():
    assert margin() < 0

def test_marine_sst_present():
    s = sst_values()
    assert len(s) > 0 and all(15.0 < x < 22.0 for x in s)

def test_marine_threshold():
    assert THRESHOLD_M == 1.0
