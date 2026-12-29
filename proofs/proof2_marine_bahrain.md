# Proof 2 — Open-Meteo Marine, Marine / Port Operations, Bahrain

## 1. Client archetype / industry / country
- Client archetype: Port and marine operations control for a Gulf harbour.
- Primary industry: Marine / Port operations.
- Fused industries: Cruise, Offshore energy.
- Country: Bahrain (BHD pricing).

## 2. Live reading
- Endpoint: `https://marine-api.open-meteo.com/v1/marine?latitude=26.2285&longitude=50.5860&hourly=wave_height,wave_period,sea_surface_temperature&forecast_days=1&timezone=UTC`
- Fetch timestamp (UTC): 2026-12-29T04:35:39Z
- Point: lat 26.2285, lon 50.5860 (Bahrain, Manama area).
- Reading: max wave height 0.30 m, min 0.14 m; sea surface temperature 18.4-18.7 C; wave period 2.4 s at 00:00 UTC. 24 hourly records.

## 3. Observation logic
- Threshold: wave height >= 1.0 m (port weather-hold threshold).
- Why defensible: Gulf port operations typically suspend tender and small-craft activity above 1.0 m significant wave height.
- What the data says: max 0.30 m is 0.70 m below threshold; calm sea state.

## 4. Alert rule and decision
- Alert rule: `marine_weather_hold` fires when max hourly wave height >= 1.0 m.
- Fires today: NO.
- Decision: no weather hold; port and tender operations proceed; continue hourly monitoring.

## 5. Named test (manual runner)
- Check names: `test_marine_alert_not_fires`, `test_marine_max_wave`, `test_marine_sst_present`.
- Output: 18 tests PASSED (see results_log.md).

## 6. Pricing (BHD, Bahrain)
- Setup: 1,200 BHD
- Annual: 2,400 BHD
- Overage: 0.005 BHD per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Observation, Threshold design, Anomaly detection, Risk assessment, Decision.
- Key insight: max wave 0.30 m with SST 18.4-18.7 C indicates calm wind sea; no swell risk for port operations.
- Decision made: no weather hold; operations proceed.
- Risk killed: avoided an unnecessary port closure and tender delay.

## 8. Anomalies and negatives
- Single point forecast (Manama) used as proxy for the whole Bahrain harbour area.
- Open-Meteo marine model, not in-situ buoy; model bias possible in shallow Gulf waters.
- Wave period short (2.4 s), consistent with local wind sea, not distant swell.

## Named specialist
Marine Weather Specialist
