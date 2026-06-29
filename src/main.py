from forecasting import HybridDemandForecaster
from monitoring import SupplierRiskMonitor


def main() -> None:
    demand_forecaster = HybridDemandForecaster()
    risk_monitor = SupplierRiskMonitor()

    demand_forecasts = demand_forecaster.forecast()
    supplier_risks = risk_monitor.scan()

    print("=== Predictive Supply Chain Risk Dashboard ===")
    print("Demand forecasts:")
    for forecast in demand_forecasts:
        print(forecast)
    print("\nSupplier risk alerts:")
    for risk in supplier_risks:
        print(risk)


if __name__ == "__main__":
    main()
