-- ============================================================================
-- LogiFlow Global Supply Chain Analytics - Advanced Analytical SQL Suite
-- ============================================================================

-- Query 1: Global Carrier Scorecard & OTIF Compliance Ranking
SELECT 
    c.carrier_name,
    c.transport_mode,
    c.tier_rating,
    COUNT(s.shipment_id) AS total_shipments,
    ROUND(SUM(s.consignment_teu_volume), 1) AS total_teus_moved,
    ROUND(AVG(s.actual_transit_days), 1) AS avg_transit_days,
    ROUND(SUM(CASE WHEN s.is_on_time_delivery THEN 1 ELSE 0 END)::NUMERIC / COUNT(s.shipment_id) * 100.0, 2) AS on_time_pct,
    ROUND(SUM(CASE WHEN s.is_in_full_delivery THEN 1 ELSE 0 END)::NUMERIC / COUNT(s.shipment_id) * 100.0, 2) AS in_full_pct,
    ROUND(SUM(CASE WHEN s.is_otif_compliant THEN 1 ELSE 0 END)::NUMERIC / COUNT(s.shipment_id) * 100.0, 2) AS otif_compliance_pct,
    ROUND(SUM(s.total_landed_freight_cost_usd), 2) AS total_freight_spend_usd,
    ROUND(SUM(s.total_landed_freight_cost_usd) / NULLIF(SUM(s.consignment_teu_volume), 0), 2) AS cost_per_teu_usd
FROM logiflow_dw.fact_shipments s
JOIN logiflow_dw.dim_carriers c ON s.carrier_key = c.carrier_key
GROUP BY c.carrier_name, c.transport_mode, c.tier_rating
ORDER BY otif_compliance_pct DESC, total_freight_spend_usd DESC;

-- Query 2: Port Terminal Congestion & Demurrage Liability CTE
WITH port_dwell_metrics AS (
    SELECT 
        p.un_locode,
        p.port_name,
        p.country_iso,
        COUNT(e.event_id) AS total_containers_processed,
        ROUND(AVG(e.total_dwell_duration_days), 2) AS mean_dwell_days,
        PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY e.total_dwell_duration_days) AS p90_dwell_days,
        SUM(CASE WHEN e.days_incurring_demurrage > 0 THEN 1 ELSE 0 END) AS penalized_containers_count,
        ROUND(SUM(e.demurrage_billed_amount), 2) AS total_demurrage_cost_usd
    FROM logiflow_dw.fact_container_events e
    JOIN logiflow_dw.dim_ports_terminals p ON e.terminal_key = p.terminal_key
    GROUP BY p.un_locode, p.port_name, p.country_iso
)
SELECT 
    un_locode,
    port_name,
    country_iso,
    total_containers_processed,
    mean_dwell_days,
    p90_dwell_days,
    ROUND((penalized_containers_count::NUMERIC / total_containers_processed) * 100.0, 2) AS demurrage_incident_rate_pct,
    total_demurrage_cost_usd,
    DENSE_RANK() OVER (ORDER BY mean_dwell_days DESC) AS congestion_rank
FROM port_dwell_metrics
ORDER BY congestion_rank ASC;

-- Query 3: Multi-Modal Corridor Transit Duration Variance & Cost Arbitrage
SELECT 
    l.lane_code,
    l.origin_port_code || ' -> ' || l.destination_port_code AS corridor,
    l.transport_mode,
    l.standard_transit_days,
    ROUND(AVG(s.actual_transit_days), 1) AS actual_avg_transit_days,
    ROUND(STDDEV(s.actual_transit_days), 2) AS transit_lead_time_volatility,
    ROUND(AVG(s.total_landed_freight_cost_usd / NULLIF(s.consignment_teu_volume, 0)), 2) AS avg_cost_per_teu,
    ROUND(SUM(s.carbon_emissions_kg_co2e) / NULLIF(SUM(s.consignment_teu_volume), 0), 2) AS avg_co2_kg_per_teu
FROM logiflow_dw.fact_shipments s
JOIN logiflow_dw.dim_shipping_lanes l ON s.lane_key = l.lane_key
GROUP BY l.lane_code, l.origin_port_code, l.destination_port_code, l.transport_mode, l.standard_transit_days
ORDER BY avg_cost_per_teu DESC;

-- Query 4: Inventory Safety Stock Breach & Stockout Risk Analysis
SELECT 
    k.abc_velocity_class,
    COUNT(DISTINCT i.sku_key) AS total_skus,
    SUM(i.on_hand_quantity) AS total_on_hand_units,
    SUM(i.in_transit_quantity) AS total_pipeline_in_transit_units,
    ROUND(AVG(i.days_of_supply_remaining), 1) AS avg_days_of_supply,
    SUM(CASE WHEN i.is_stockout_risk THEN 1 ELSE 0 END) AS active_stockout_alerts,
    ROUND(SUM(CASE WHEN i.is_stockout_risk THEN 1 ELSE 0 END)::NUMERIC / COUNT(i.snapshot_id) * 100.0, 2) AS stockout_alert_rate_pct
FROM logiflow_dw.fact_inventory_snapshots i
JOIN logiflow_dw.dim_skus k ON i.sku_key = k.sku_key
GROUP BY k.abc_velocity_class
ORDER BY stockout_alert_rate_pct DESC;
