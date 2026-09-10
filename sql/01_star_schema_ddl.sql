-- ============================================================================
-- LogiFlow Global Freight & Supply Chain Intelligence Data Warehouse
-- Star Schema DDL (PostgreSQL 16 Enterprise Spec)
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS logiflow_dw;
SET search_path TO logiflow_dw, public;

-- ----------------------------------------------------------------------------
-- 1. DIMENSION TABLES
-- ----------------------------------------------------------------------------

-- 1.1 Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    day_name VARCHAR(12) NOT NULL,
    is_weekend BOOLEAN NOT NULL,
    month INT NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name VARCHAR(12) NOT NULL,
    quarter INT NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    year INT NOT NULL,
    fiscal_quarter VARCHAR(8) NOT NULL
);

-- 1.2 Freight Carriers Dimension
CREATE TABLE IF NOT EXISTS dim_carriers (
    carrier_key SERIAL PRIMARY KEY,
    carrier_code VARCHAR(16) NOT NULL UNIQUE,
    carrier_name VARCHAR(100) NOT NULL,
    transport_mode VARCHAR(30) NOT NULL, -- Ocean (FCL/LCL), Air Freight, Intermodal Rail, FTL Truckload
    tier_rating VARCHAR(10) NOT NULL, -- Tier 1 Global Alliance, Tier 2 Regional, Spot Broker
    contract_start_date DATE NOT NULL,
    contract_end_date DATE NOT NULL,
    sla_on_time_target_pct NUMERIC(5, 2) NOT NULL DEFAULT 95.0
);

-- 1.3 Shipping Corridor / Lane Dimension
CREATE TABLE IF NOT EXISTS dim_shipping_lanes (
    lane_key SERIAL PRIMARY KEY,
    lane_code VARCHAR(32) NOT NULL UNIQUE, -- e.g., LANE-SHA-LAX-OCEAN
    origin_region VARCHAR(50) NOT NULL,
    origin_country VARCHAR(50) NOT NULL,
    origin_port_code VARCHAR(10) NOT NULL,
    destination_region VARCHAR(50) NOT NULL,
    destination_country VARCHAR(50) NOT NULL,
    destination_port_code VARCHAR(10) NOT NULL,
    transport_mode VARCHAR(30) NOT NULL,
    standard_transit_days INT NOT NULL,
    nautical_miles_distance NUMERIC(10, 2) NOT NULL
);

-- 1.4 Global Container Port Terminals Dimension
CREATE TABLE IF NOT EXISTS dim_ports_terminals (
    terminal_key SERIAL PRIMARY KEY,
    un_locode VARCHAR(10) NOT NULL UNIQUE, -- e.g., USLAX, NLRTM, SGSIN, CNSHA
    port_name VARCHAR(100) NOT NULL,
    country_iso VARCHAR(3) NOT NULL,
    annual_teu_capacity_millions NUMERIC(6, 2) NOT NULL,
    free_time_days_allowance INT NOT NULL DEFAULT 4,
    congestion_risk_tier VARCHAR(10) DEFAULT 'MEDIUM' -- LOW, MEDIUM, HIGH, CRITICAL
);

-- 1.5 SKU / Product Master Dimension
CREATE TABLE IF NOT EXISTS dim_skus (
    sku_key BIGSERIAL PRIMARY KEY,
    sku_code VARCHAR(32) NOT NULL UNIQUE,
    sku_name VARCHAR(150) NOT NULL,
    product_category VARCHAR(50) NOT NULL,
    abc_velocity_class VARCHAR(2) NOT NULL, -- A (Fast), B (Medium), C (Slow)
    unit_cost_usd NUMERIC(10, 2) NOT NULL,
    unit_weight_kg NUMERIC(8, 2) NOT NULL,
    annual_holding_cost_rate NUMERIC(4, 2) NOT NULL DEFAULT 0.20,
    safety_stock_threshold INT NOT NULL
);

-- 1.6 Supplier / Vendor Dimension
CREATE TABLE IF NOT EXISTS dim_suppliers (
    supplier_key SERIAL PRIMARY KEY,
    supplier_code VARCHAR(32) NOT NULL UNIQUE,
    supplier_name VARCHAR(100) NOT NULL,
    country_origin VARCHAR(50) NOT NULL,
    lead_time_days INT NOT NULL,
    supplier_quality_score NUMERIC(5, 2) NOT NULL,
    esg_compliance_rating VARCHAR(5) NOT NULL
);

-- ----------------------------------------------------------------------------
-- 2. FACT TABLES
-- ----------------------------------------------------------------------------

-- 2.1 Freight Shipments Fact
CREATE TABLE IF NOT EXISTS fact_shipments (
    shipment_id BIGSERIAL PRIMARY KEY,
    shipment_tracking_num VARCHAR(40) NOT NULL UNIQUE,
    pickup_date_key INT NOT NULL REFERENCES dim_date(date_key),
    actual_delivery_date_key INT REFERENCES dim_date(date_key),
    carrier_key INT NOT NULL REFERENCES dim_carriers(carrier_key),
    lane_key INT NOT NULL REFERENCES dim_shipping_lanes(lane_key),
    supplier_key INT NOT NULL REFERENCES dim_suppliers(supplier_key),
    
    consignment_teu_volume NUMERIC(8, 2) NOT NULL DEFAULT 1.0,
    cargo_weight_kg NUMERIC(10, 2) NOT NULL,
    planned_transit_days INT NOT NULL,
    actual_transit_days INT NOT NULL,
    is_on_time_delivery BOOLEAN NOT NULL,
    is_in_full_delivery BOOLEAN NOT NULL,
    is_otif_compliant BOOLEAN GENERATED ALWAYS AS (is_on_time_delivery AND is_in_full_delivery) STORED,
    
    base_freight_cost_usd NUMERIC(12, 2) NOT NULL,
    bunker_fuel_surcharge_usd NUMERIC(10, 2) NOT NULL,
    accessorial_charges_usd NUMERIC(10, 2) DEFAULT 0.00,
    demurrage_detention_charges_usd NUMERIC(10, 2) DEFAULT 0.00,
    total_landed_freight_cost_usd NUMERIC(12, 2) GENERATED ALWAYS AS (
        base_freight_cost_usd + bunker_fuel_surcharge_usd + accessorial_charges_usd + demurrage_detention_charges_usd
    ) STORED,
    carbon_emissions_kg_co2e NUMERIC(10, 2) NOT NULL
);

-- 2.2 Container Port Terminal Events & Dwell Fact
CREATE TABLE IF NOT EXISTS fact_container_events (
    event_id BIGSERIAL PRIMARY KEY,
    container_num VARCHAR(20) NOT NULL,
    terminal_key INT NOT NULL REFERENCES dim_ports_terminals(terminal_key),
    gate_in_date_key INT NOT NULL REFERENCES dim_date(date_key),
    vessel_discharge_time TIMESTAMP NOT NULL,
    customs_release_time TIMESTAMP NOT NULL,
    gate_out_time TIMESTAMP NOT NULL,
    total_dwell_duration_days NUMERIC(6, 2) NOT NULL,
    free_days_allowed INT NOT NULL DEFAULT 4,
    days_incurring_demurrage NUMERIC(6, 2) GENERATED ALWAYS AS (
        GREATEST(0, total_dwell_duration_days - free_days_allowed)
    ) STORED,
    demurrage_billed_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00
);

-- 2.3 Periodic Inventory Snapshot & EOQ Fact
CREATE TABLE IF NOT EXISTS fact_inventory_snapshots (
    snapshot_id BIGSERIAL PRIMARY KEY,
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    sku_key BIGINT NOT NULL REFERENCES dim_skus(sku_key),
    warehouse_code VARCHAR(20) NOT NULL,
    on_hand_quantity INT NOT NULL,
    in_transit_quantity INT NOT NULL,
    allocated_quantity INT NOT NULL,
    available_to_promise_qty INT GENERATED ALWAYS AS (on_hand_quantity + in_transit_quantity - allocated_quantity) STORED,
    safety_stock_level INT NOT NULL,
    daily_consumption_run_rate INT NOT NULL,
    days_of_supply_remaining NUMERIC(6, 2) GENERATED ALWAYS AS (
        CASE WHEN daily_consumption_run_rate > 0 THEN on_hand_quantity::NUMERIC / daily_consumption_run_rate ELSE 999 END
    ) STORED,
    is_stockout_risk BOOLEAN GENERATED ALWAYS AS (on_hand_quantity < safety_stock_level) STORED
);

-- ----------------------------------------------------------------------------
-- 3. INDEXES FOR PERFORMANCE
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_ship_carrier ON fact_shipments(carrier_key);
CREATE INDEX IF NOT EXISTS idx_ship_lane ON fact_shipments(lane_key);
CREATE INDEX IF NOT EXISTS idx_ship_pickup ON fact_shipments(pickup_date_key);
CREATE INDEX IF NOT EXISTS idx_cont_terminal ON fact_container_events(terminal_key);
CREATE INDEX IF NOT EXISTS idx_inv_sku_date ON fact_inventory_snapshots(sku_key, date_key);
