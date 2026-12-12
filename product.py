class Product:
    """A single product in the online store."""

    def __init__(self, name, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative.")
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"{self.name} | price: {self.price:.2f} EUR | quantity: {self.quantity}")

    def update_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity
