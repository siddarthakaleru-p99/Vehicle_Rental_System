from src.models.car import Car
from src.models.truck import Truck
from src.models.motorcycle import Motorcycle
from src.models.customer import Customer
from src.repositories.vehicle_repository import VehicleRepository
from src.repositories.customer_repository import CustomerRepository
from src.repositories.rental_repository import RentalRepository
from src.pricing.daily_pricing import DailyPricing
from src.pricing.weekly_pricing import WeeklyPricing
from src.services.rental_service import RentalService
from src.services.notification_service import NotificationService
from src.algorithms.vehicle_search import (
    sort_vehicles,
    binary_search_by_min_rate,
    binary_search_by_max_rate,
    filter_by_rate_range,
)


def setup():
    vehicle_repo = VehicleRepository()
    customer_repo = CustomerRepository()
    rental_repo = RentalRepository()

    vehicle_repo.add(Car("V1", "Toyota", "Camry", 2023, "ABC-1234", 55.00))
    vehicle_repo.add(Car("V2", "Honda", "Civic", 2022, "XYZ-5678", 45.00))
    vehicle_repo.add(Car("V3", "BMW", "3-Series", 2024, "BMW-0001", 85.00))
    vehicle_repo.add(Truck("V4", "Ford", "F-150", 2023, "TRK-9999", 90.00))
    vehicle_repo.add(Truck("V5", "Volvo", "FH16", 2022, "TRK-1111", 120.00))
    vehicle_repo.add(Motorcycle("V6", "Harley-Davidson", "Sportster", 2021, "MOT-4321", 35.00))
    vehicle_repo.add(Motorcycle("V7", "Yamaha", "MT-07", 2023, "MOT-7777", 30.00))

    return vehicle_repo, customer_repo, rental_repo


def divider():
    print("-" * 50)


def print_vehicle(v):
    status = "Available" if v.is_available() else "Rented"
    print("  [%s] %s %s %s  $%.2f/day  (%s)" % (
        v.vehicle_id, v.year, v.make, v.model, v.daily_rate, status
    ))


def print_rental(r):
    print("  [%s] Vehicle: %s | %d days | $%.2f | %s | %s" % (
        r.rental_id, r.vehicle_id, r.days, r.total_cost,
        r.pricing_strategy, r.status.value
    ))


def find_customer(customer_repo):
    cid = input("Customer ID: ").strip()
    customer = customer_repo.get_by_id(cid)
    if customer is None:
        print("No customer found with ID '%s'." % cid)
    return customer


def pick_customer(customer_repo):
    print("  [1] Existing user")
    print("  [2] New user")
    choice = input("Choice: ").strip()

    if choice == "1":
        all_customers = customer_repo.get_all()
        if not all_customers:
            print("No registered customers yet.")
            return None
        print("\nRegistered customers:")
        for c in all_customers:
            print("  [%s] %s" % (c.customer_id, c.full_name))
        return find_customer(customer_repo)

    elif choice == "2":
        name = input("Enter your full name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return None
        parts = name.split(None, 1)
        first = parts[0]
        last = parts[1] if len(parts) > 1 else ""
        new_id = "C%d" % (len(customer_repo.get_all()) + 1)
        while customer_repo.get_by_id(new_id) is not None:
            new_id = "C%d" % (int(new_id[1:]) + 1)
        customer = Customer(new_id, first, last)
        customer_repo.add(customer)
        print("New customer created: [%s] %s" % (new_id, customer.full_name))
        return customer

    else:
        print("Invalid choice.")
        return None


def menu_browse(vehicle_repo):
    while True:
        print("\n-- Browse & Search --")
        print("  [1] All available vehicles")
        print("  [2] Sort vehicles")
        print("  [3] Find cheapest vehicle above a min rate")
        print("  [4] Find best vehicle within a budget")
        print("  [5] Filter by price range")
        print("  [0] Back")
        choice = input("Choice: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            divider()
            available = [v for v in vehicle_repo.get_all() if v.is_available()]
            if not available:
                print("No vehicles available.")
            for v in available:
                print_vehicle(v)

        elif choice == "2":
            print("Sort by: [1] Rate  [2] Year  [3] Type")
            s = input("Choice: ").strip()
            key_map = {"1": "rate", "2": "year", "3": "type"}
            key = key_map.get(s, "rate")
            print("Order: [1] Ascending  [2] Descending")
            asc = input("Choice: ").strip() != "2"
            divider()
            for v in sort_vehicles(vehicle_repo.get_all(), by=key, ascending=asc):
                print_vehicle(v)

        elif choice == "3":
            try:
                min_rate = float(input("Min rate ($): ").strip())
                sorted_v = sort_vehicles(vehicle_repo.get_all(), by="rate")
                result = binary_search_by_min_rate(sorted_v, min_rate)
                divider()
                if result:
                    print("Cheapest vehicle at or above $%.2f:" % min_rate)
                    print_vehicle(result)
                else:
                    print("No vehicle found at or above $%.2f/day." % min_rate)
            except ValueError:
                print("Invalid input.")

        elif choice == "4":
            try:
                budget = float(input("Max budget ($/day): ").strip())
                sorted_v = sort_vehicles(vehicle_repo.get_all(), by="rate")
                result = binary_search_by_max_rate(sorted_v, budget)
                divider()
                if result:
                    print("Best vehicle within $%.2f/day:" % budget)
                    print_vehicle(result)
                else:
                    print("No vehicle found within $%.2f/day." % budget)
            except ValueError:
                print("Invalid input.")

        elif choice == "5":
            try:
                lo = float(input("Min rate ($): ").strip())
                hi = float(input("Max rate ($): ").strip())
                sorted_v = sort_vehicles(vehicle_repo.get_all(), by="rate")
                results = filter_by_rate_range(sorted_v, lo, hi)
                divider()
                if results:
                    for v in results:
                        print_vehicle(v)
                else:
                    print("No vehicles in that range.")
            except ValueError as e:
                print("Error: %s" % e)


def menu_rent(vehicle_repo, customer_repo, rental_repo):
    customer = pick_customer(customer_repo)
    if customer is None:
        return

    print("\nAvailable vehicles:")
    divider()
    available = [v for v in vehicle_repo.get_all() if v.is_available()]
    if not available:
        print("No vehicles available.")
        return
    for v in available:
        print_vehicle(v)

    vid = input("\nVehicle ID: ").strip()

    try:
        days = int(input("Number of days: ").strip())
    except ValueError:
        print("Invalid number of days.")
        return

    if days >= 7:
        pricing = WeeklyPricing()
        print("Pricing: Weekly (%s)" % WeeklyPricing.discount_breakdown(days))
    else:
        pricing = DailyPricing()
        print("Pricing: Daily (flat rate, no discount)")

    service = RentalService(vehicle_repo, customer_repo, rental_repo, pricing, NotificationService())

    try:
        rental = service.rent_vehicle(customer.customer_id, vid, days)
        divider()
        print("Rental confirmed.")
        print_rental(rental)
    except ValueError as e:
        print("Error: %s" % e)


def menu_return(vehicle_repo, customer_repo, rental_repo):
    rid = input("Rental ID: ").strip()
    service = RentalService(vehicle_repo, customer_repo, rental_repo, DailyPricing(), NotificationService())
    try:
        rental = service.return_vehicle(rid)
        divider()
        print("Vehicle returned.")
        print_rental(rental)
    except ValueError as e:
        print("Error: %s" % e)


def menu_cancel(vehicle_repo, customer_repo, rental_repo):
    rid = input("Rental ID: ").strip()
    service = RentalService(vehicle_repo, customer_repo, rental_repo, DailyPricing(), NotificationService())
    try:
        rental = service.cancel_rental(rid)
        divider()
        print("Rental cancelled.")
        print_rental(rental)
    except ValueError as e:
        print("Error: %s" % e)


def menu_history(vehicle_repo, customer_repo, rental_repo):
    print("\nRegistered customers:")
    for c in customer_repo.get_all():
        print("  [%s] %s" % (c.customer_id, c.full_name))
    customer = find_customer(customer_repo)
    if customer is None:
        return
    service = RentalService(vehicle_repo, customer_repo, rental_repo, DailyPricing(), NotificationService())
    history = service.get_customer_rental_history(customer.customer_id)
    divider()
    if not history:
        print("No rental history for %s." % customer.full_name)
        return
    print("Rental history for %s:" % customer.full_name)
    for r in history:
        print_rental(r)


def main():
    vehicle_repo, customer_repo, rental_repo = setup()

    print("\nWelcome to Vehicle Rental System")

    while True:
        print("\n" + "=" * 50)
        print("  Main Menu")
        print("=" * 50)
        print("  [1] Browse & Search Vehicles")
        print("  [2] Rent a Vehicle")
        print("  [3] Return a Vehicle")
        print("  [4] Cancel a Rental")
        print("  [5] My Rental History")
        print("  [0] Exit")
        divider()

        choice = input("Choice: ").strip()

        if choice == "0":
            print("Goodbye.")
            break
        elif choice == "1":
            menu_browse(vehicle_repo)
        elif choice == "2":
            menu_rent(vehicle_repo, customer_repo, rental_repo)
        elif choice == "3":
            menu_return(vehicle_repo, customer_repo, rental_repo)
        elif choice == "4":
            menu_cancel(vehicle_repo, customer_repo, rental_repo)
        elif choice == "5":
            menu_history(vehicle_repo, customer_repo, rental_repo)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
