from src.interfaces.i_pricing import IPricingStrategy


_DISCOUNT_TIERS = (
    (14, 0.20),
    (7,  0.10),
)


class WeeklyPricing(IPricingStrategy):

    def calculate(self, base_rate, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than zero.")
        if base_rate < 0:
            raise ValueError("Base rate cannot be negative.")
        discount = self._resolve_discount(days)
        return round(base_rate * days * (1 - discount), 2)

    def description(self):
        return "Weekly Pricing (tiered discount: 7d=10%, 14d=20%)"

    @staticmethod
    def _resolve_discount(days):
        for min_days, discount_rate in _DISCOUNT_TIERS:
            if days >= min_days:
                return discount_rate
        return 0.0

    @staticmethod
    def discount_breakdown(days):
        for min_days, rate in _DISCOUNT_TIERS:
            if days >= min_days:
                return "%d%% discount (>= %d days)" % (int(rate * 100), min_days)
        return "No discount (< 7 days)"
