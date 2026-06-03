from src.interfaces.i_repository import IRepository
from src.models.rental import RentalStatus


class RentalRepository(IRepository):

    def __init__(self):
        self._store = {}

    def add(self, entity):
        if entity.rental_id in self._store:
            raise ValueError("Rental " + entity.rental_id + " already exists.")
        self._store[entity.rental_id] = entity

    def get_by_id(self, entity_id):
        return self._store.get(entity_id)

    def get_all(self):
        return list(self._store.values())

    def update(self, entity):
        self._store[entity.rental_id] = entity

    def delete(self, entity_id):
        del self._store[entity_id]

    def get_by_customer(self, customer_id):
        return [r for r in self._store.values() if r.customer_id == customer_id]
