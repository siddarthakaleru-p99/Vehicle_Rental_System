from src.interfaces.i_repository import IRepository


class CustomerRepository(IRepository):

    def __init__(self):
        self._store = {}

    def add(self, entity):
        if entity.customer_id in self._store:
            raise ValueError("Customer " + entity.customer_id + " already exists.")
        self._store[entity.customer_id] = entity

    def get_by_id(self, entity_id):
        return self._store.get(entity_id)

    def get_all(self):
        return list(self._store.values())

    def update(self, entity):
        self._store[entity.customer_id] = entity

    def delete(self, entity_id):
        del self._store[entity_id]
