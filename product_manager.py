class ProductManager:
    """Manages the list of available products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        if not self.products:
            print("No products available.")
        for product in self.products:
            product.display_info()

    def total_value(self):
        return sum(product.total_value() for product in self.products)
