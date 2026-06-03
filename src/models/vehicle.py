from abc import abstractmethod
from enum import Enum
from src.interfaces.i_rentable import IRentable


class VehicleType(Enum):
    CAR = "Car"
    TRUCK = "Truck"
    MOTORCYCLE = "Motorcycle"


class Vehicle(IRentable):

    def __init__(self, vehicle_id, make, model, year, license_plate, daily_rate):
        self.vehicle_id = vehicle_id
        self.make = make
        self.model = model
        self.year = year
        self.license_plate = license_plate
        self.daily_rate = daily_rate
        self._available = True

    @property
    @abstractmethod
    def vehicle_type(self):
        pass

    def is_available(self):
        return self._available

    def mark_rented(self):
        if not self._available:
            raise ValueError("Vehicle " + self.vehicle_id + " is already rented.")
        self._available = False

    def mark_returned(self):
        if self._available:
            raise ValueError("Vehicle " + self.vehicle_id + " was not rented.")
        self._available = True

    def __str__(self):
        status = "Available" if self._available else "Rented"
        return (
            "[" + self.vehicle_type.value + "] "
            + str(self.year) + " " + self.make + " " + self.model
            + " | Plate: " + self.license_plate
            + " | Rate: $" + str(self.daily_rate) + "/day"
            + " | Status: " + status
        )
