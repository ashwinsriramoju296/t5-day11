# Proof 3 — NASA EONET open events, Supply Chain / Logistics, EU

## 1. Client archetype / industry / country
- Client archetype: European supply chain and logistics risk analytics firm.
- Primary industry: Supply chain / Logistics.
- Fused industries: Agriculture, Insurance.
- Country: EU (Germany-based client, EUR pricing).

## 2. Live reading
- Endpoint: `https://eonet.gsfc.nasa.gov/api/v3/events?status=open&limit=100`
- Fetch timestamp (UTC): 2026-12-29T04:35:39Z
- Reading: 100 open events total; 89 Wildfires, 9 Volcanoes, 1 Severe Storm, 1 Sea and Lake Ice.

## 3. Observation logic
- Threshold: open wildfires >= 50 triggers supply-chain alert.
- Why defensible: above 50 concurrent open wildfires indicates a global wildfire season stress that can disrupt agricultural supply and transport routes.
- What the data says: 89 open wildfires, 39 above threshold; alert condition met.

## 4. Alert rule and decision
- Alert rule: `eonet_wildfire` fires when open wildfire count >= 50.
- Fires today: YES.
- Decision: activate wildfire risk monitoring for EU supply chain; reroute logistics away from active fire zones; notify procurement and insurance.

## 5. Named test (manual runner)
- Check names: `test_eonet_alert_fires`, `test_eonet_wildfires_above_threshold`, `test_eonet_total_events`.
- Output: 18 tests PASSED (see results_log.md).

## 6. Pricing (EUR, EU)
- Setup: 4,000 EUR
- Annual: 8,000 EUR
- Overage: 0.01 EUR per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Observation, Threshold design, Anomaly detection, Risk assessment, Decision.
- Key insight: 89 of 100 open events are wildfires (89%), so wildfire is the dominant natural hazard today; supply chain exposure is concentrated in fire-prone regions.
- Decision made: activate wildfire monitoring and reroute logistics.
- Risk killed: avoided silent accumulation of wildfire exposure in procurement plans.

## 8. Anomalies and negatives
- EONET returns up to 100 open events (API limit); actual global open count may exceed 100.
- Event dates vary (cyclone 08P dated 2026-12-22); open events persist across days.
- No severity or area field in the basic event payload; only category and geometry.

## Named specialist
Wildfire Risk Specialist
