<div align="center">

# 🚢 LogiFlow: Global Freight & Supply Chain Intelligence

**Multi-Modal Logistics Telemetry, OTIF Performance & Star-Schema Data Warehouse**

[![CI Analytics Pipeline](https://github.com/abdussatarkhan/LogiFlow-Global-SupplyChain-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/abdussatarkhan/LogiFlow-Global-SupplyChain-Analytics/actions)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16.0-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Semantic_Model-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg?style=flat-square)](https://github.com/abdussatarkhan/LogiFlow-Global-SupplyChain-Analytics)

[Executive Summary](#-executive-summary) • [Architecture & Warehouse](#-star-schema-data-warehouse) • [Visual Analytics Suite](#-visual-analytics-suite-light-edition) • [Advanced SQL Queries](#-advanced-sql-analytics-suite) • [Quickstart & Tests](#-quickstart--reproduction)

</div>

<div align="center">

[![Daily Streak](https://img.shields.io/badge/Daily%20Streak-Active%20%F0%9F%94%A5-brightgreen?style=flat-square&logo=github)](https://github.com/abdussatarkhan)
[![Master Portfolio](https://img.shields.io/badge/Portfolio-50%2B%20Enterprise%20Projects-0e75b6?style=flat-square&logo=github)](https://github.com/abdussatarkhan/abdussatarkhan)
[![Author: Abdussatar](https://img.shields.io/badge/Author-Abdussatar-24292e?style=flat-square&logo=github)](https://github.com/abdussatarkhan)

</div>


---

## 📋 Executive Summary

Global supply chains manage multi-modal transportation networks spanning ocean container fleets, air cargo, intermodal rail, and long-haul trucking. Unplanned port dwell bottlenecks, demurrage penalties, and carrier SLA breaches cost global shippers billions annually.

**LogiFlow** is an enterprise supply chain data warehouse and analytical intelligence suite designed to monitor:
1. **On-Time In-Full (OTIF) Delivery Performance**: Tracking carrier SLA compliance against a strict 95.0% enterprise threshold.
2. **Multi-Modal Freight Unit Economics**: Cost per TEU, ton-mile rate volatility, and bunker fuel surcharge tracking across 78 active global shipping lanes.
3. **Port Terminal Congestion & Demurrage Liability**: Dwell-time duration monitoring across major global ports (LA/Long Beach, Rotterdam, Shanghai, Singapore) to eliminate free-time penalty exposure.
4. **Inventory Policy & EOQ Optimization**: Economic Order Quantity (EOQ) cost curves, ABC velocity classification, and safety stock breach early warning alerts.

---

## 📊 Visual Analytics Suite (Light Edition)

### 1️⃣ Global Freight & Logistics Command Center
Executive command center capturing 94.6% global OTIF compliance, 142.5K active TEU transit volume, $48.2M freight spend optimization, 12-month multi-modal OTIF trends (Ocean vs. Air Cargo), carrier on-time benchmarks, and carbon emission intensities.

<p align="center">
  <img src="screenshots/01_global_logistics_kpi.png" alt="Global Logistics KPI Hub" width="95%" />
</p>

---

### 2️⃣ Shipping Corridor Transit & Rate Economics
Port-to-port transit duration distributions across major ocean trade corridors (Shanghai → LA, Shenzhen → Rotterdam, Hamburg → NYC), alongside contract rate ($/TEU) vs. delivery reliability scatter frontiers.

<p align="center">
  <img src="screenshots/02_lane_transit_and_cost.png" alt="Shipping Corridor Transit and Rate Economics" width="95%" />
</p>

---

### 3️⃣ Global Port Dwell Time & Demurrage Bottlenecks
Container terminal median dwell times across Tier-1 global hub ports compared against the 3.0-day congestion threshold, combined with tiered demurrage & detention fee escalation curves.

<p align="center">
  <img src="screenshots/03_port_dwell_congestion.png" alt="Global Port Dwell Time and Demurrage Bottlenecks" width="95%" />
</p>

---

### 4️⃣ Inventory EOQ & Safety Stock Optimization Frontier
Economic Order Quantity (EOQ) total inventory cost curves balancing ordering expenses against annual carrying charges, plus ABC SKU velocity categorization mapped to revenue contribution.

<p align="center">
  <img src="screenshots/04_inventory_eoq_safety_stock.png" alt="Inventory EOQ and Safety Stock Optimization" width="95%" />
</p>

---

## 🗄️ Star Schema Data Warehouse

The LogiFlow dimensional model is built in PostgreSQL 16 to handle millions of freight telemetry events, container gate milestones, and daily inventory snapshots.

```
                    ┌─────────────────────────┐
                    │       dim_date          │
                    └────────────┬────────────┘
                                 │
                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│     dim_carriers     ├──►│     fact_shipments      │◄──┤   dim_shipping_lanes    │
└──────────────────────┘   └─────────────┬───────────┘   └─────────────────────────┘
                                         │
       ┌─────────────────────────────────┼─────────────────────────────────┐
       ▼                                 ▼                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│ dim_ports_terminals  │   │        dim_skus         │   │      dim_suppliers      │
└──────────────────────┘   └─────────────────────────┘   └─────────────────────────┘
       ▲                                 ▲
       │                                 │
┌──────┴──────────────────────┐   ┌──────┴──────────────────────┐
│   fact_container_events     │   │  fact_inventory_snapshots   │
└─────────────────────────────┘   └─────────────────────────────┘
```

### Table Dictionary

| Table Name | Type | Granularity | Key Metrics / Attributes |
|---|---|---|---|
| `dim_carriers` | Dimension | 1 row per logistics provider | Carrier code, transport mode, alliance tier, SLA target % |
| `dim_shipping_lanes` | Dimension | 1 row per corridor | Origin/destination ports, mode, standard transit days, nautical miles |
| `dim_ports_terminals` | Dimension | 1 row per container port | UN/LOCODE, country ISO, annual TEU capacity, free time allowance |
| `dim_skus` | Dimension | 1 row per product SKU | ABC velocity class, unit cost, weight (kg), holding cost rate |
| `dim_suppliers` | Dimension | 1 row per vendor | Supplier code, origin country, lead time days, quality score |
| `dim_date` | Dimension | 1 row per calendar day | Date key, day name, month, quarter, fiscal quarter |
| `fact_shipments` | Fact | 1 row per freight consignment | TEU volume, actual transit days, OTIF flag, landed cost, CO2e (kg) |
| `fact_container_events` | Fact | 1 row per container dwell event| Gate-in/out, customs release, total dwell days, demurrage charges |
| `fact_inventory_snapshots` | Periodic Snapshot | 1 row per SKU per day | On-hand qty, in-transit qty, days of supply, stockout alert flag |

---

## 💻 Advanced SQL Analytics Suite

### 1. Carrier Scorecard & OTIF Compliance Ranking
```sql
SELECT 
    c.carrier_name,
    c.transport_mode,
    COUNT(s.shipment_id) AS total_shipments,
    ROUND(SUM(s.consignment_teu_volume), 1) AS total_teus_moved,
    ROUND(AVG(s.actual_transit_days), 1) AS avg_transit_days,
    ROUND(SUM(CASE WHEN s.is_otif_compliant THEN 1 ELSE 0 END)::NUMERIC / COUNT(s.shipment_id) * 100.0, 2) AS otif_compliance_pct,
    ROUND(SUM(s.total_landed_freight_cost_usd), 2) AS total_freight_spend_usd,
    ROUND(SUM(s.total_landed_freight_cost_usd) / NULLIF(SUM(s.consignment_teu_volume), 0), 2) AS cost_per_teu_usd
FROM logiflow_dw.fact_shipments s
JOIN logiflow_dw.dim_carriers c ON s.carrier_key = c.carrier_key
GROUP BY c.carrier_name, c.transport_mode
ORDER BY otif_compliance_pct DESC;
```

### 2. Port Terminal Dwell Time & Demurrage Liability CTE
```sql
WITH port_dwell_metrics AS (
    SELECT 
        p.un_locode,
        p.port_name,
        COUNT(e.event_id) AS total_containers_processed,
        ROUND(AVG(e.total_dwell_duration_days), 2) AS mean_dwell_days,
        SUM(CASE WHEN e.days_incurring_demurrage > 0 THEN 1 ELSE 0 END) AS penalized_containers_count,
        ROUND(SUM(e.demurrage_billed_amount), 2) AS total_demurrage_cost_usd
    FROM logiflow_dw.fact_container_events e
    JOIN logiflow_dw.dim_ports_terminals p ON e.terminal_key = p.terminal_key
    GROUP BY p.un_locode, p.port_name
)
SELECT 
    un_locode,
    port_name,
    total_containers_processed,
    mean_dwell_days,
    ROUND((penalized_containers_count::NUMERIC / total_containers_processed) * 100.0, 2) AS demurrage_incident_rate_pct,
    total_demurrage_cost_usd,
    DENSE_RANK() OVER (ORDER BY mean_dwell_days DESC) AS congestion_rank
FROM port_dwell_metrics
ORDER BY congestion_rank ASC;
```

---

## 🚀 Quickstart & Reproduction

### 1. Environment Setup
```bash
git clone https://github.com/abdussatarkhan/LogiFlow-Global-SupplyChain-Analytics.git
cd LogiFlow-Global-SupplyChain-Analytics
pip install -r requirements.txt
```

### 2. Generate Synthetic Freight Logistics Data
```bash
python scripts/01_generate_synthetic_data.py --shipments 10000 --out data
```

### 3. Generate Visual Analytics Screenshots
```bash
python scripts/02_generate_light_figures.py
```

### 4. Run Automated Test Suite
```bash
pytest tests/ -v
```

---

## 👨‍💻 Author & Connect

**Abdussatar** — AI Engineer & Data Analytics Specialist  
- GitHub: [@abdussatarkhan](https://github.com/abdussatarkhan)  
- LinkedIn: [linkedin.com/in/abdus-satar-5150813b5](https://www.linkedin.com/in/abdus-satar-5150813b5/)  
- Email: [satarabdus692@gmail.com](mailto:satarabdus692@gmail.com)


---

<div align="center">

### 👨‍💻 Maintained by [Abdussatar (@abdussatarkhan)](https://github.com/abdussatarkhan)
Part of the **[Master Enterprise Data Analytics & AI Portfolio](https://github.com/abdussatarkhan/abdussatarkhan)**.

⭐ If you find this repository valuable, consider dropping a star! ⭐

</div>
