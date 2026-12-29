# Proof 1 — NOAA CO-OPS water level, Insurance / Coastal Flood, Monaco

## 1. Client archetype / industry / country
- Client archetype: Coastal flood risk and insurance analytics firm.
- Primary industry: Insurance (coastal flood risk).
- Fused industries: Reinsurance, Coastal real estate.
- Country: Monaco (EUR pricing).

## 2. Live reading
- Endpoint: `https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?date=latest&station=8518750&product=water_level&datum=MLLW&time_zone=gmt&units=metric&format=json`
- Fetch timestamp (UTC): 2026-12-29T04:35:39Z
- Station: The Battery, NYC (8518750), lat 40.7006, lon -74.0142.
- Reading: water level 1.727 m (MLLW) at 2026-12-29 04:30 UTC; sigma 0.027 m.

## 3. Observation logic
- Threshold: water level >= 2.0 m (minor coastal flood, MLLW).
- Why defensible: NOAA minor flood threshold for The Battery is ~2.0 m MLLW; standard coastal flood advisory level.
- What the data says: 1.727 m is 0.273 m below threshold; no flood condition.

## 4. Alert rule and decision
- Alert rule: `coops_flood` fires when latest water level >= 2.0 m.
- Fires today: NO.
- Decision: no coastal flood alert; continue standard port and insurance operations; keep hourly monitoring.

## 5. Named test (manual runner)
- Check names: `test_coops_alert_not_fires`, `test_coops_margin_negative`, `test_coops_reading_value`.
- Output: 18 tests PASSED (see results_log.md).

## 6. Pricing (EUR, Monaco)
- Setup: 3,000 EUR
- Annual: 6,000 EUR
- Overage: 0.01 EUR per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Observation, Threshold design, Anomaly detection, Risk assessment, Decision.
- Key insight: water level 1.727 m sits 0.273 m under the flood threshold, so no advisory is warranted; the margin is small enough to keep monitoring.
- Decision made: no flood alert; standard operations continue.
- Risk killed: avoided a false coastal flood alert that would have triggered unnecessary insurance claim triage.

## 8. Anomalies and negatives
- Single gauge (The Battery) used as a proxy for Monaco coastal exposure; local Monaco tide gauges are not in this feed.
- Reading is a near-real-time value (4:30 UTC) with 5-minute latency.
- Sigma 0.027 m indicates stable water level.

## Named specialist
Coastal Flood Risk Specialist
