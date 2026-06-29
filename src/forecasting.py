from dataclasses import dataclass
from typing import List


@dataclass
class DemandRecord:
    sku: str
    baseline_forecast: int
    holiday_lift: float
    promotion_lift: float
    weather_risk: float


@dataclass
class DemandForecast:
    sku: str
    projected_units: int
    confidence_band: str


class HybridDemandForecaster:
    def __init__(self) -> None:
        self.records = [
            DemandRecord("SKU-101", 1240, 0.08, 0.11, -0.01),
            DemandRecord("SKU-204", 860, 0.02, 0.09, 0.03),
            DemandRecord("SKU-330", 1520, 0.06, 0.15, 0.01),
        ]

    def forecast(self) -> List[DemandForecast]:
        forecasts: List[DemandForecast] = []
        for record in self.records:
            adjustment = 1 + record.holiday_lift + record.promotion_lift - record.weather_risk
            projected_units = int(record.baseline_forecast * adjustment)
            confidence_band = "high" if adjustment < 1.18 else "medium"
            forecasts.append(DemandForecast(record.sku, projected_units, confidence_band))
        return forecasts
