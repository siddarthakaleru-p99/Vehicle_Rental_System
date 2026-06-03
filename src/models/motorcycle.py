from src.models.vehicle import Vehicle, VehicleType


class Motorcycle(Vehicle):

    def __init__(self, vehicle_id, make, model, year, license_plate, daily_rate, engine_cc=600, has_sidecar=False):
        super().__init__(vehicle_id, make, model, year, license_plate, daily_rate)
        self.engine_cc = engine_cc
        self.has_sidecar = has_sidecar

    @property
    def vehicle_type(self):
        return VehicleType.MOTORCYCLE

    def __str__(self):
        sidecar = "Yes" if self.has_sidecar else "No"
        return super().__str__() + " | Engine: %dcc | Sidecar: %s" % (self.engine_cc, sidecar)
