import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.coops_observer import load, latest_reading, alert_fires, THRESHOLD_M, margin

def test_coops_data_exists():
    data = load()
    assert "data" in data and len(data["data"]) >= 1

def test_coops_reading_value():
    ts, v = latest_reading()
    assert isinstance(v, float)
    assert 0.0 < v < 5.0

def test_coops_alert_not_fires():
    assert alert_fires() is False

def test_coops_margin_negative():
    assert margin() < 0

def test_coops_threshold():
    assert THRESHOLD_M == 2.0
