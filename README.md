# Vehicle Rental System

A command-line vehicle rental application built in Python. It demonstrates object-oriented design, SOLID principles, design patterns, and search algorithms working together in a real domain.

---

## How to Run

```
python main.py
```

No external dependencies. Python 3.x only.

---

## Project Structure

```
Vehicle_Rental_System/
├── main.py                          # CLI entry point
├── src/
│   ├── interfaces/
│   │   ├── i_pricing.py             # IPricingStrategy (ABC)
│   │   ├── i_rentable.py            # IRentable (ABC)
│   │   └── i_repository.py          # IRepository (ABC)
│   ├── models/
│   │   ├── vehicle.py               # Abstract Vehicle base class + VehicleType enum
│   │   ├── car.py                   # Car (extends Vehicle)
│   │   ├── truck.py                 # Truck (extends Vehicle)
│   │   ├── motorcycle.py            # Motorcycle (extends Vehicle)
│   │   ├── customer.py              # Customer model
│   │   └── rental.py                # Rental model + RentalStatus enum
│   ├── pricing/
│   │   ├── daily_pricing.py         # Flat per-day pricing
│   │   └── weekly_pricing.py        # Tiered discount pricing
│   ├── repositories/
│   │   ├── vehicle_repository.py    # In-memory vehicle store
│   │   ├── customer_repository.py   # In-memory customer store
│   │   └── rental_repository.py     # In-memory rental store
│   ├── services/
│   │   ├── rental_service.py        # Core business logic
│   │   └── notification_service.py  # Console notifications
│   └── algorithms/
│       └── vehicle_search.py        # Sort + binary search functions
└── tests/
    ├── test_models.py
    ├── test_pricing.py
    ├── test_rental_service.py
    ├── test_repositories.py
    ├── test_notification_service.py
    ├── test_vehicle_search.py
    └── test_cli.py
```

---

## CLI Menu

```
Main Menu
  [1] Browse & Search Vehicles
       [1] View all available vehicles
       [2] Sort by rate / year / type
       [3] Cheapest vehicle above a minimum rate (binary search)
       [4] Best vehicle within a budget (binary search)
       [5] Filter by price range (binary search)
  [2] Rent a Vehicle
       - Choose existing user (by ID) or create new user (by name)
       - Select vehicle
       - Enter number of days
       - Pricing is chosen automatically (daily < 7 days, weekly >= 7 days)
  [3] Return a Vehicle
  [4] Cancel a Rental
  [5] My Rental History
  [0] Exit
```

---

## Key Design Decisions

- No database. All data is stored in in-memory Python dicts inside repository classes.
- Pricing strategy is injected into `RentalService` — swapping pricing never touches service logic.
- Algorithms live in their own module, completely decoupled from the domain models.
- The CLI in `main.py` only handles input/output. All business logic is in `RentalService`.
