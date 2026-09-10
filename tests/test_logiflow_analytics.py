"""
LogiFlow Global Supply Chain Analytics - Automated Test Suite
"""

import pytest
import numpy as np

def test_otif_compliance_logic():
    on_time = True
    in_full = True
    otif = on_time and in_full
    assert otif is True

    on_time_delayed = False
    otif_failed = on_time_delayed and in_full
    assert otif_failed is False

def test_economic_order_quantity_math():
    annual_demand = 12000
    order_cost = 150.0
    holding_cost_unit = 5.0
    
    eoq = np.sqrt((2 * annual_demand * order_cost) / holding_cost_unit)
    assert round(eoq, 2) == 848.53

def test_demurrage_free_time_deduction():
    total_dwell_days = 7.5
    free_days = 4.0
    chargeable_days = max(0.0, total_dwell_days - free_days)
    assert chargeable_days == 3.5

def test_total_freight_cost_reconciliation():
    base_cost = 2400.00
    bunker_surcharge = 288.00
    accessorial = 150.00
    demurrage = 350.00
    total_landed_cost = base_cost + bunker_surcharge + accessorial + demurrage
    assert total_landed_cost == 3188.00
