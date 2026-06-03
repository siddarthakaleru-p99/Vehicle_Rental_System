from enum import Enum


class RentalStatus(Enum):
    ACTIVE = "Active"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"


class Rental:

    def __init__(self, rental_id, customer_id, vehicle_id, days, total_cost, pricing_strategy):
        self.rental_id = rental_id
        self.customer_id = customer_id
        self.vehicle_id = vehicle_id
        self.days = days
        self.total_cost = total_cost
        self.pricing_strategy = pricing_strategy
        self.status = RentalStatus.ACTIVE

    def complete(self):
        if self.status != RentalStatus.ACTIVE:
            raise ValueError("Rental " + self.rental_id + " is not active.")
        self.status = RentalStatus.COMPLETED

    def cancel(self):
        if self.status != RentalStatus.ACTIVE:
            raise ValueError("Rental " + self.rental_id + " cannot be cancelled.")
        self.status = RentalStatus.CANCELLED

    def __str__(self):
        return (
            "Rental [" + self.rental_id + "]"
            + " | Customer: " + self.customer_id
            + " | Vehicle: " + self.vehicle_id
            + " | Days: " + str(self.days)
            + " | Cost: $" + str(self.total_cost)
            + " | " + self.pricing_strategy
            + " | " + self.status.value
        )
