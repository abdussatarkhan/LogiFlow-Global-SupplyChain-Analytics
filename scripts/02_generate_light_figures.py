"""
LogiFlow Global Supply Chain Analytics - Light Theme Figure Generator
Generates 4 high-resolution, modern light-themed logistics dashboard visualizations.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
import seaborn as sns

# Set global light styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.facecolor'] = '#FFFFFF'
plt.rcParams['axes.facecolor'] = '#FFFFFF'
plt.rcParams['text.color'] = '#0F172A'
plt.rcParams['axes.labelcolor'] = '#334155'
plt.rcParams['xtick.color'] = '#475569'
plt.rcParams['ytick.color'] = '#475569'

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Figure 1: Global Logistics & Supply Chain KPI Hub (Light Theme)
# -------------------------------------------------------------
def generate_fig1_logistics_kpis():
    fig = plt.figure(figsize=(15, 8.5), facecolor='#FAFAFA')
    gs = fig.add_gridspec(3, 3, height_ratios=[0.9, 1.3, 1.3], hspace=0.38, wspace=0.28)
    
    # Header area
    ax_head = fig.add_subplot(gs[0, :])
    ax_head.axis('off')
    
    ax_head.text(0.01, 0.82, "LogiFlow Global Freight & Supply Chain Command Center", 
                 fontsize=19, weight='bold', color='#0F172A')
    ax_head.text(0.01, 0.58, "Multi-Modal Logistics Intelligence | OTIF Performance, Freight Cost Index & Port Dwell", 
                 fontsize=11.5, color='#64748B')
    
    # 4 KPI Cards
    kpis = [
        {"title": "GLOBAL ON-TIME IN-FULL (OTIF)", "val": "94.6%", "sub": "+2.8% vs Q3 Benchmark (Target 95%)", "col": "#059669", "alert": "OPTIMAL"},
        {"title": "ACTIVE FREIGHT VOLUME", "val": "142.5K TEU", "sub": "78 Active Multi-Modal Shipping Lanes", "col": "#2563EB", "alert": "ACTIVE"},
        {"title": "AVG PORT DWELL TIME", "val": "3.18 Days", "sub": "-0.74d vs Prior Year Average", "col": "#0D9488", "alert": "REDUCED"},
        {"title": "FREIGHT SPEND OPTIMIZATION", "val": "$48.2M", "sub": "6.4% Cost Avoidance via Dynamic Routing", "col": "#7C3AED", "alert": "EFFICIENT"}
    ]
    
    for i, k in enumerate(kpis):
        x = 0.01 + i * 0.245
        rect = patches.FancyBboxPatch((x, 0.02), 0.232, 0.44, boxstyle="round,pad=0.015,rounding_size=0.02",
                                      facecolor='#FFFFFF', edgecolor='#E2E8F0', linewidth=1.2)
        ax_head.add_patch(rect)
        ax_head.text(x + 0.015, 0.34, k["title"], fontsize=8.5, weight='bold', color='#64748B')
        ax_head.text(x + 0.015, 0.16, k["val"], fontsize=15, weight='bold', color=k["col"])
        ax_head.text(x + 0.015, 0.06, k["sub"], fontsize=8, color='#475569')
        ax_head.text(x + 0.17, 0.34, k["alert"], fontsize=8, weight='bold', color=k["col"])

    # Chart 1: Monthly OTIF Delivery Trajectory
    ax1 = fig.add_subplot(gs[1, 0:2])
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    otif_ocean = [91.2, 92.4, 93.1, 94.0, 93.8, 94.5, 95.1, 94.8, 95.4, 94.2, 93.9, 94.6]
    otif_air = [96.4, 97.1, 96.8, 97.5, 98.0, 97.4, 98.2, 97.9, 98.4, 97.8, 97.2, 98.1]
    
    ax1.plot(months, otif_air, color='#059669', marker='s', linewidth=2.2, label='Air Cargo OTIF (%)')
    ax1.plot(months, otif_ocean, color='#2563EB', marker='o', linewidth=2.5, label='Ocean Freight OTIF (%)')
    ax1.axhline(95.0, color='#F59E0B', linestyle='--', linewidth=1.8, label='Target OTIF SLA (95%)')
    
    ax1.set_title("12-Month Multi-Modal OTIF Delivery Performance", fontsize=12, weight='bold', color='#0F172A', pad=10)
    ax1.set_ylabel("OTIF Compliance (%)", fontsize=10, weight='bold')
    ax1.set_ylim(88, 100)
    ax1.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    # Chart 2: Spend by Freight Mode
    ax2 = fig.add_subplot(gs[1, 2])
    modes = ['Ocean (FCL/LCL)', 'Air Freight', 'Intermodal Rail', 'Full Truckload (FTL)']
    spend = [24.8, 12.4, 6.8, 4.2]
    colors_mode = ['#2563EB', '#0D9488', '#F59E0B', '#7C3AED']
    
    bars = ax2.barh(modes[::-1], spend[::-1], color=colors_mode[::-1], height=0.6)
    ax2.set_title("Freight Spend Breakdown ($M)", fontsize=12, weight='bold', color='#0F172A', pad=10)
    ax2.set_xlabel("Spend ($ Millions)", fontsize=10, weight='bold')
    ax2.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    for b in bars:
        ax2.text(b.get_width() + 0.5, b.get_y() + 0.18, f"${b.get_width():.1f}M", fontsize=9, weight='bold', color='#334155')

    # Chart 3: Carrier Reliability vs Cost/TEU
    ax3 = fig.add_subplot(gs[2, 0])
    carriers = ['Maersk', 'MSC', 'CMA CGM', 'Hapag-Lloyd', 'ONE']
    on_time = [95.2, 94.1, 93.8, 96.0, 93.4]
    ax3.bar(carriers, on_time, color=['#2563EB', '#3B82F6', '#60A5FA', '#059669', '#94A3B8'], width=0.55)
    ax3.set_title("Tier-1 Carrier On-Time Performance", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax3.set_ylabel("On-Time Delivery (%)", fontsize=9.5, weight='bold')
    ax3.set_ylim(90, 100)
    ax3.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, v in enumerate(on_time):
        ax3.text(i, v + 0.3, f"{v}%", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # Chart 4: Lead Time Volatility (Days)
    ax4 = fig.add_subplot(gs[2, 1])
    lanes_short = ['Asia-NA West', 'Asia-Europe', 'Transatlantic', 'Intra-Asia', 'NA Intermodal']
    planned_lt = [18, 26, 14, 6, 4]
    actual_lt = [20.4, 28.1, 15.2, 6.4, 4.3]
    
    x = np.arange(len(lanes_short))
    ax4.bar(x - 0.18, planned_lt, width=0.35, label='Planned Lead Time', color='#94A3B8')
    ax4.bar(x + 0.18, actual_lt, width=0.35, label='Actual Lead Time', color='#2563EB')
    ax4.set_xticks(x)
    ax4.set_xticklabels(lanes_short, fontsize=8.5)
    ax4.set_title("Corridor Lead Time vs Scheduled Target (Days)", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax4.set_ylabel("Days", fontsize=9.5, weight='bold')
    ax4.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax4.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8)

    # Chart 5: Supply Chain Carbon Footprint (CO2e per TEU-km)
    ax5 = fig.add_subplot(gs[2, 2])
    quarters = ['Q1-24', 'Q2-24', 'Q3-24', 'Q4-24']
    co2 = [48.2, 45.6, 43.1, 40.8]
    ax5.plot(quarters, co2, color='#059669', marker='o', linewidth=2.5)
    ax5.fill_between(quarters, co2, 35, color='#059669', alpha=0.12)
    ax5.set_title("Carbon Intensity Index (g CO2e / TEU-km)", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax5.set_ylabel("g CO2e / TEU-km", fontsize=9.5, weight='bold')
    ax5.set_ylim(35, 52)
    ax5.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, txt in enumerate(co2):
        ax5.annotate(f"{txt}g", (quarters[i], co2[i] + 0.7), ha='center', fontsize=9, weight='bold', color='#059669')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_global_logistics_kpi.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 01_global_logistics_kpi.png")

# -------------------------------------------------------------
# Figure 2: Shipping Corridor Transit & Rate Economics (Light Theme)
# -------------------------------------------------------------
def generate_fig2_lane_transit():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. Lane Transit Time Boxplot Distributions
    np.random.seed(42)
    lane_names = ['Shanghai → LA', 'Shenzhen → Rdam', 'Hamburg → NYC', 'Singapore → Tokyo', 'Busan → Long Beach']
    transit_data = [
        np.random.normal(16.5, 1.8, 150),
        np.random.normal(27.2, 2.4, 150),
        np.random.normal(13.8, 1.2, 150),
        np.random.normal(6.8, 0.8, 150),
        np.random.normal(15.2, 1.5, 150)
    ]
    
    bplot = ax1.boxplot(transit_data, vert=False, patch_artist=True, tick_labels=lane_names,
                        medianprops=dict(color='#DC2626', linewidth=2),
                        boxprops=dict(facecolor='#E0E7FF', edgecolor='#4338CA', linewidth=1.2),
                        whiskerprops=dict(color='#475569', linewidth=1.2),
                        capprops=dict(color='#475569', linewidth=1.2),
                        flierprops=dict(marker='o', markersize=4, markerfacecolor='#F59E0B', markeredgecolor='none'))
    
    ax1.set_title("Ocean Corridor Transit Duration Distributions (Port-to-Port Days)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("Transit Duration (Days)", fontsize=10, weight='bold')
    ax1.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')

    # 2. Freight Cost / TEU vs On-Time Delivery Scatter
    n_shipments = 220
    teu_cost = np.random.uniform(1400, 3800, n_shipments)
    reliability = 82 + 15 / (1 + np.exp(-( (teu_cost - 2200)/500 ))) + np.random.normal(0, 1.8, n_shipments)
    reliability = np.clip(reliability, 75, 99.5)
    volume_teu = np.random.uniform(20, 500, n_shipments)
    
    scatter = ax2.scatter(teu_cost, reliability, c=volume_teu, s=55, cmap='coolwarm', alpha=0.8, edgecolors='#94A3B8', linewidth=0.5)
    cbar = plt.colorbar(scatter, ax=ax2)
    cbar.set_label('Consignment Volume (TEUs)', fontsize=9.5, weight='bold', color='#334155')
    
    ax2.axvline(2500, color='#059669', linestyle='--', linewidth=1.5, label='Target Benchmark Rate ($2,500/TEU)')
    ax2.set_title("Contract Freight Rate ($/TEU) vs SLA Reliability (%)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_xlabel("Spot & Contract Rate ($/TEU)", fontsize=10, weight='bold')
    ax2.set_ylabel("On-Time SLA Delivery (%)", fontsize=10, weight='bold')
    ax2.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_lane_transit_and_cost.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 02_lane_transit_and_cost.png")

# -------------------------------------------------------------
# Figure 3: Global Port Dwell Time & Demurrage Bottlenecks (Light Theme)
# -------------------------------------------------------------
def generate_fig3_port_dwell():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. Port Dwell Time by Terminal (Days)
    ports = ['Port of LA', 'Long Beach', 'Rotterdam', 'Hamburg', 'Singapore', 'Shanghai', 'Ningbo', 'Jebel Ali']
    dwell_days = [3.8, 3.5, 2.9, 3.4, 1.8, 2.1, 2.3, 2.7]
    colors_ports = ['#EF4444' if d >= 3.5 else '#3B82F6' if d >= 2.5 else '#10B981' for d in dwell_days]
    
    bars = ax1.barh(ports[::-1], dwell_days[::-1], color=colors_ports[::-1], height=0.6, edgecolor='#CBD5E1')
    ax1.set_title("Global Container Terminal Median Dwell Time (Days)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("Median Port Dwell (Days)", fontsize=10, weight='bold')
    ax1.axvline(3.0, color='#F59E0B', linestyle=':', linewidth=1.8, label='Congestion Warning Limit (3.0d)')
    ax1.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)
    for b in bars:
        ax1.text(b.get_width() + 0.08, b.get_y() + 0.18, f"{b.get_width():.1f}d", fontsize=9, weight='bold', color='#334155')

    # 2. Demurrage & Detention Cost vs Free-Time Expiry
    days_past_free = np.arange(1, 15)
    demurrage_per_day = np.where(days_past_free <= 4, 125, np.where(days_past_free <= 8, 225, 375))
    cumulative_cost = np.cumsum(demurrage_per_day)
    
    ax2.step(days_past_free, demurrage_per_day, where='mid', color='#DC2626', linewidth=2.5, label='Tiered Daily Penalty ($/Day)')
    ax2_twin = ax2.twinx()
    ax2_twin.plot(days_past_free, cumulative_cost, color='#2563EB', marker='o', linewidth=2, label='Cumulative Demurrage Cost ($)')
    
    ax2.set_xticks(days_past_free)
    ax2.set_title("Port Demurrage & Detention Escalation Penalty Model", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_xlabel("Days Past Free Time Allowance", fontsize=10, weight='bold')
    ax2.set_ylabel("Daily Fee ($/Container)", fontsize=10, weight='bold', color='#DC2626')
    ax2_twin.set_ylabel("Total Cumulative Fee ($)", fontsize=10, weight='bold', color='#2563EB')
    ax2.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_port_dwell_congestion.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 03_port_dwell_congestion.png")

# -------------------------------------------------------------
# Figure 4: Inventory EOQ & Safety Stock Optimization (Light Theme)
# -------------------------------------------------------------
def generate_fig4_inventory_eoq():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. Economic Order Quantity (EOQ) Total Cost Curve
    order_qty = np.linspace(100, 2000, 200)
    annual_demand = 12000
    order_cost = 150
    holding_cost_unit = 5.0
    
    annual_order_cost = (annual_demand / order_qty) * order_cost
    annual_holding_cost = (order_qty / 2) * holding_cost_unit
    total_cost = annual_order_cost + annual_holding_cost
    
    eoq_optimal = np.sqrt((2 * annual_demand * order_cost) / holding_cost_unit)
    min_cost = (annual_demand / eoq_optimal) * order_cost + (eoq_optimal / 2) * holding_cost_unit
    
    ax1.plot(order_qty, annual_order_cost, color='#F59E0B', linestyle='--', linewidth=2, label='Annual Ordering Cost')
    ax1.plot(order_qty, annual_holding_cost, color='#0D9488', linestyle='--', linewidth=2, label='Annual Carrying/Holding Cost')
    ax1.plot(order_qty, total_cost, color='#2563EB', linewidth=2.8, label='Total Inventory Policy Cost')
    
    ax1.scatter([eoq_optimal], [min_cost], color='#DC2626', s=120, zorder=5)
    ax1.annotate(f"Optimal EOQ: {int(eoq_optimal):,} Units\nMin Cost: ${int(min_cost):,}/yr", 
                 (eoq_optimal + 50, min_cost + 800), fontsize=9.5, weight='bold', color='#1E293B')
    
    ax1.set_title("Economic Order Quantity (EOQ) Total Cost Optimization Frontier", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("Order Batch Size (Units)", fontsize=10, weight='bold')
    ax1.set_ylabel("Annual Cost ($)", fontsize=10, weight='bold')
    ax1.set_ylim(0, 25000)
    ax1.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='upper right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)

    # 2. SKU Velocity (ABC / FSN Matrix)
    sku_categories = ['Fast Movers (A)', 'Medium Velocity (B)', 'Slow Movers (C)', 'Non-Moving / Obsolete']
    sku_counts = [420, 1150, 2480, 680]
    revenue_contrib = [72.4, 21.2, 5.8, 0.6]
    
    x = np.arange(len(sku_categories))
    ax2.bar(x - 0.18, [c / sum(sku_counts) * 100 for c in sku_counts], width=0.35, label='% of Total SKU Count', color='#94A3B8')
    ax2.bar(x + 0.18, revenue_contrib, width=0.35, label='% of Revenue Contribution', color='#2563EB')
    ax2.set_xticks(x)
    ax2.set_xticklabels(sku_categories, fontsize=8.5, weight='bold')
    ax2.set_title("ABC Velocity Inventory Categorization vs Revenue Contribution", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_ylabel("Percentage (%)", fontsize=10, weight='bold')
    ax2.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='upper right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_inventory_eoq_safety_stock.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 04_inventory_eoq_safety_stock.png")

if __name__ == "__main__":
    generate_fig1_logistics_kpis()
    generate_fig2_lane_transit()
    generate_fig3_port_dwell()
    generate_fig4_inventory_eoq()
    print("All 4 LogiFlow light-themed figures created successfully.")
