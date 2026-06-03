from abc import ABC, abstractmethod


class IPricingStrategy(ABC):

    @abstractmethod
    def calculate(self, base_rate, days):
        pass

    @abstractmethod
    def description(self):
        pass
