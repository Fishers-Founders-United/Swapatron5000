# power_budget.py
# Calculations for solar, battery, and lighting power requirements

class PowerBudget:
    def __init__(self):
        # Load assumptions
        self.controller_power_w = 0.5  # ESP32-class, Wi-Fi on only for upload window
        self.sensor_power_w = 0.0  # One reading per minute
        self.led_strip_power_w = 1.0  # LED strip power
        self.led_hours_per_day = 4  # Hours of LED usage per night
        
        # Solar assumptions (UK December worst case)
        self.solar_yield_kwh_per_kw_per_day = 0.3  # 0.3 kWh per kW of panel per day
        self.panel_size_w = 20  # 20 W panel
        
        # Battery assumptions
        self.days_of_autonomy = 7  # 7 days of autonomy

    def calculate_daily_load(self):
        """Calculate total daily power consumption in Wh."""
        controller_wh = self.controller_power_w * 24  # 0.5 W * 24h = 12 Wh/day
        sensor_wh = self.sensor_power_w * 24  # ~0 Wh
        led_wh = self.led_strip_power_w * self.led_hours_per_day  # 1 W * 4h = 4 Wh/day
        return controller_wh + sensor_wh + led_wh

    def calculate_solar_generation(self):
        """Calculate daily solar generation in Wh."""
        return (self.solar_yield_kwh_per_kw_per_day * self.panel_size_w) / 1000  # 0.3 * 20W = 6 Wh/day

    def calculate_battery_capacity(self):
        """Calculate required battery capacity in Wh."""
        daily_load = self.calculate_daily_load()
        solar_generation = self.calculate_solar_generation()
        net_daily_deficit = daily_load - solar_generation  # 16 Wh - 6 Wh = 10 Wh deficit
        return net_daily_deficit * self.days_of_autonomy  # 10 Wh * 7 days = 70 Wh

    def get_summary(self):
        """Generate a summary of the power budget calculations."""
        daily_load = self.calculate_daily_load()
        solar_generation = self.calculate_solar_generation()
        battery_capacity = self.calculate_battery_capacity()
        
        return {
            "daily_load_wh": daily_load,
            "solar_generation_wh": solar_generation,
            "net_daily_deficit_wh": daily_load - solar_generation,
            "battery_capacity_wh": battery_capacity,
            "recommendations": [
                "Consider a 50 W panel for ~15 Wh/day generation",
                "Reduce LED usage to 3 hours/night (12 Wh/day total load)",
                "Both options (larger panel + reduced LED usage) recommended for UK climate"
            ]
        }

# Example usage
if __name__ == "__main__":
    budget = PowerBudget()
    summary = budget.get_summary()
    print("Power Budget Summary:")
    for key, value in summary.items():
        if key == "recommendations":
            print(f"- {key}:")
            for rec in value:
                print(f"  - {rec}")
        else:
            print(f"- {key}: {value}")