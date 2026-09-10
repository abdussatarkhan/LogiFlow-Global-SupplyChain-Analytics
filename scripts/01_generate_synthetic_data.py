"""
LogiFlow Synthetic Supply Chain Data Generator
Generates realistic freight shipments, port dwell events, and inventory records.
"""

import argparse
import datetime
import os
import random
import pandas as pd
import numpy as np

def generate_logiflow_dataset(n_shipments=10000, output_dir="data"):
    os.makedirs(output_dir, exist_ok=True)
    random.seed(42)
    np.random.seed(42)
    
    print(f"Generating LogiFlow supply chain dataset: {n_shipments} shipments...")
    
    # 1. Carriers
    carriers = [
        {"key": 1, "code": "MAERSK", "name": "Maersk Line", "mode": "Ocean", "target_otif": 95.0},
        {"key": 2, "code": "MSC", "name": "Mediterranean Shipping Co", "mode": "Ocean", "target_otif": 94.0},
        {"key": 3, "code": "CMACGM", "name": "CMA CGM Group", "mode": "Ocean", "target_otif": 93.5},
        {"key": 4, "code": "HAPAG", "name": "Hapag-Lloyd", "mode": "Ocean", "target_otif": 96.0},
        {"key": 5, "code": "FEDEX_AIR", "name": "FedEx Express Cargo", "mode": "Air Freight", "target_otif": 98.0},
        {"key": 6, "code": "DHL_GLOBAL", "name": "DHL Global Forwarding", "mode": "Air Freight", "target_otif": 97.5}
    ]
    
    # 2. Lanes
    lanes = [
        {"key": 1, "code": "LANE-SHA-LAX", "origin": "CNSHA", "dest": "USLAX", "mode": "Ocean", "std_days": 16},
        {"key": 2, "code": "LANE-SZX-RTM", "origin": "CNSZX", "dest": "NLRTM", "mode": "Ocean", "std_days": 26},
        {"key": 3, "code": "LANE-HAM-NYC", "origin": "DEHAM", "dest": "USNYC", "mode": "Ocean", "std_days": 14},
        {"key": 4, "code": "LANE-SIN-HND", "origin": "SGSIN", "dest": "JPHND", "mode": "Air Freight", "std_days": 2},
        {"key": 5, "code": "LANE-PVG-ORD", "origin": "CNPVG", "dest": "USORD", "mode": "Air Freight", "std_days": 3}
    ]
    
    # 3. Shipments
    shipments = []
    base_date = datetime.date(2024, 1, 1)
    
    for i in range(1, n_shipments + 1):
        carrier = random.choice(carriers)
        # Filter lanes by mode
        matching_lanes = [l for l in lanes if l["mode"] == carrier["mode"]]
        lane = random.choice(matching_lanes)
        
        pickup_date = base_date + datetime.timedelta(days=random.randint(0, 364))
        
        # Simulate transit variance
        delay = int(np.random.exponential(1.2)) if random.random() < 0.18 else 0
        actual_transit = lane["std_days"] + delay
        delivery_date = pickup_date + datetime.timedelta(days=actual_transit)
        
        is_on_time = actual_transit <= lane["std_days"]
        is_in_full = random.random() > 0.02
        is_otif = is_on_time and is_in_full
        
        teus = round(float(np.clip(np.random.exponential(8), 1, 120)), 1)
        base_rate = 2200.0 if carrier["mode"] == "Ocean" else 7500.0
        base_cost = round(teus * base_rate * np.random.uniform(0.9, 1.2), 2)
        bunker = round(base_cost * 0.12, 2)
        accessorial = round(base_cost * random.choice([0.0, 0.03, 0.08]), 2)
        total_freight_cost = base_cost + bunker + accessorial
        
        shipments.append({
            "shipment_id": i,
            "tracking_number": f"TRK-{i:07d}",
            "pickup_date": pickup_date.strftime("%Y-%m-%d"),
            "delivery_date": delivery_date.strftime("%Y-%m-%d"),
            "carrier_code": carrier["code"],
            "lane_code": lane["code"],
            "transport_mode": carrier["mode"],
            "teu_volume": teus,
            "planned_transit_days": lane["std_days"],
            "actual_transit_days": actual_transit,
            "is_on_time": is_on_time,
            "is_in_full": is_in_full,
            "is_otif_compliant": is_otif,
            "base_cost_usd": base_cost,
            "bunker_surcharge_usd": bunker,
            "total_landed_freight_cost_usd": round(total_freight_cost, 2),
            "carbon_kg_co2e": round(teus * actual_transit * 42.5, 2)
        })
        
    df_shipments = pd.DataFrame(shipments)
    df_shipments.to_csv(os.path.join(output_dir, "fact_shipments.csv"), index=False)
    
    print(f"LogiFlow dataset generated successfully in {output_dir}/")
    print(f"  • Shipments: {len(df_shipments):,}")
    print(f"  • Global OTIF Compliance: {df_shipments['is_otif_compliant'].mean()*100:.2f}%")
    print(f"  • Total Freight Spend: ${df_shipments['total_landed_freight_cost_usd'].sum():,.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LogiFlow Supply Chain Data Generator")
    parser.add_argument("--shipments", type=int, default=10000)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    
    generate_logiflow_dataset(args.shipments, args.out)
