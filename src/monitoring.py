from dataclasses import dataclass
from typing import List


@dataclass
class SupplierRisk:
    supplier: str
    lead_time_days: int
    lead_time_zscore: float
    anomaly_detected: bool
    expected_delay_days: int


class SupplierRiskMonitor:
    def scan(self) -> List[SupplierRisk]:
        return [
            SupplierRisk("NorthGrid Components", 23, 2.6, True, 11),
            SupplierRisk("Metro Freight Lines", 9, 0.4, False, 3),
            SupplierRisk("BluePeak Packaging", 19, 2.1, True, 8),
            SupplierRisk("Zenith Industrial", 8, 0.2, False, 2),
        ]
