from dataclasses import dataclass
from typing import List


@dataclass
class SupplierRisk:
    supplier: str
    risk_score: float
    anomaly_detected: bool
    expected_delay_days: int


def forecast_supply_chain_risk() -> List[SupplierRisk]:
    return [
        SupplierRisk("NorthGrid Components", 0.81, True, 11),
        SupplierRisk("Metro Freight Lines", 0.44, False, 3),
        SupplierRisk("BluePeak Packaging", 0.72, True, 8),
        SupplierRisk("Zenith Industrial", 0.39, False, 2),
    ]


if __name__ == "__main__":
    print("Demand forecasting + supplier anomaly monitor initialized")
    for risk in forecast_supply_chain_risk():
        print(risk)
