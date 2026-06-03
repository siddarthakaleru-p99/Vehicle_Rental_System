import uuid

from src.models.rental import Rental, RentalStatus
from src.services.notification_service import NotificationService


class RentalService:

    def __init__(self, vehicle_repo, customer_repo, rental_repo, pricing_strategy, notification_service):
        self._vehicle_repo = vehicle_repo
        self._customer_repo = customer_repo
        self._rental_repo = rental_repo
        self._pricing = pricing_strategy
        self._notifier = notification_service

    def rent_vehicle(self, customer_id, vehicle_id, days):
        if days < 1:
            raise ValueError("Rental days must be at least 1.")

        customer = self._customer_repo.get_by_id(customer_id)
        if customer is None:
            raise ValueError("Customer " + customer_id + " not found.")
        if not customer.is_active:
            raise ValueError("Customer " + customer_id + " is inactive.")

        vehicle = self._vehicle_repo.get_by_id(vehicle_id)
        if vehicle is None:
            raise ValueError("Vehicle " + vehicle_id + " not found.")
        if not vehicle.is_available():
            raise ValueError("Vehicle " + vehicle_id + " is not available.")

        total_cost = self._pricing.calculate(vehicle.daily_rate, days)
        rental = Rental(str(uuid.uuid4())[:4].upper(), customer_id, vehicle_id, days, total_cost, self._pricing.description())

        vehicle.mark_rented()
        self._vehicle_repo.update(vehicle)
        self._rental_repo.add(rental)
        self._notifier.notify_rental_confirmed(customer, vehicle, rental)
        return rental

    def return_vehicle(self, rental_id):
        rental = self._rental_repo.get_by_id(rental_id)
        if rental is None or rental.status != RentalStatus.ACTIVE:
            raise ValueError("Rental " + rental_id + " not found or not active.")

        vehicle = self._vehicle_repo.get_by_id(rental.vehicle_id)
        customer = self._customer_repo.get_by_id(rental.customer_id)

        rental.complete()
        vehicle.mark_returned()
        self._vehicle_repo.update(vehicle)
        self._rental_repo.update(rental)
        self._notifier.notify_rental_returned(customer, vehicle, rental)
        return rental

    def cancel_rental(self, rental_id):
        rental = self._rental_repo.get_by_id(rental_id)
        if rental is None or rental.status != RentalStatus.ACTIVE:
            raise ValueError("Rental " + rental_id + " not found or not active.")

        vehicle = self._vehicle_repo.get_by_id(rental.vehicle_id)
        customer = self._customer_repo.get_by_id(rental.customer_id)

        rental.cancel()
        vehicle.mark_returned()
        self._vehicle_repo.update(vehicle)
        self._rental_repo.update(rental)
        self._notifier.notify_rental_cancelled(customer, rental)
        return rental

    def list_available_vehicles(self):
        return [v for v in self._vehicle_repo.get_all() if v.is_available()]

    def get_customer_rental_history(self, customer_id):
        return self._rental_repo.get_by_customer(customer_id)
