"""Aggregator test runner for Track 5 Day 11."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import test_coops, test_marine_bahrain, test_eonet

if __name__ == "__main__":
    tests = []
    for m in (test_coops, test_marine_bahrain, test_eonet):
        tests += [v for k, v in m.__dict__.items() if k.startswith("test_")]
    passed = failed = 0
    for t in tests:
        try:
            t(); passed += 1; print(f"PASS: {t.__name__}")
        except Exception as e:
            failed += 1; print(f"FAIL: {t.__name__} - {e}")
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(0 if failed == 0 else 1)
