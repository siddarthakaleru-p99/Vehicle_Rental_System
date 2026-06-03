class NotificationService:

    def notify_rental_confirmed(self, customer, vehicle, rental):
        print("\n[Rental Confirmed]")
        print("Customer: " + customer.full_name)
        print("Vehicle: " + str(vehicle.year) + " " + vehicle.make + " " + vehicle.model)
        print("Days: " + str(rental.days))
        print("Total Cost: $" + str(rental.total_cost) + " | " + rental.pricing_strategy)
        print("Rental ID: " + rental.rental_id)

    def notify_rental_returned(self, customer, vehicle, rental):
        print("\n[Vehicle Returned]")
        print("Customer: " + customer.full_name)
        print("Vehicle: " + vehicle.make + " " + vehicle.model)
        print("Rental ID: " + rental.rental_id + " completed.")

    def notify_rental_cancelled(self, customer, rental):
        print("\n[Rental Cancelled]")
        print("Customer: " + customer.full_name)
        print("Rental ID: " + rental.rental_id + " cancelled.")
