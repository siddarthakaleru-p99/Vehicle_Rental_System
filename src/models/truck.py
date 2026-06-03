from src.models.vehicle import Vehicle, VehicleType


class Truck(Vehicle):

    def __init__(self, vehicle_id, make, model, year, license_plate, daily_rate, cargo_capacity=5000, num_axles=2):
        super().__init__(vehicle_id, make, model, year, license_plate, daily_rate)
        self.cargo_capacity = cargo_capacity
        self.num_axles = num_axles

    @property
    def vehicle_type(self):
        return VehicleType.TRUCK

    def __str__(self):
        return super().__str__() + " | Capacity: %dkg | Axles: %d" % (self.cargo_capacity, self.num_axles)
