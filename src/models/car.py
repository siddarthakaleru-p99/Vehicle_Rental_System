from src.models.vehicle import Vehicle, VehicleType


class Car(Vehicle):

    def __init__(self, vehicle_id, make, model, year, license_plate, daily_rate, num_doors=4, trunk_capacity=400):
        super().__init__(vehicle_id, make, model, year, license_plate, daily_rate)
        self.num_doors = num_doors
        self.trunk_capacity = trunk_capacity

    @property
    def vehicle_type(self):
        return VehicleType.CAR

    def __str__(self):
        return super().__str__() + " | Doors: %d | Trunk: %dL" % (self.num_doors, self.trunk_capacity)
