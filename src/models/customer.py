class Customer:

    def __init__(self, customer_id, first_name, last_name):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.is_active = True

    @property
    def full_name(self):
        return self.first_name + " " + self.last_name

    def __str__(self):
        return "Customer [" + self.customer_id + "] " + self.full_name
