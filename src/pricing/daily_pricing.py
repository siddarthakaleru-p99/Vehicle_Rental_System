from src.interfaces.i_pricing import IPricingStrategy


class DailyPricing(IPricingStrategy):

    def calculate(self, base_rate, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")
        if base_rate < 0:
            raise ValueError("Base rate cannot be negative.")
        return round(base_rate * days, 2)

    def description(self):
        return "Daily Pricing (no discount)"
