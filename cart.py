from product import Product


class Cart:
    """Shopping cart for a customer."""

    def __init__(self):
        self.cart_items = []

    def add_product(self, product, quantity=1):
        if quantity < 1 or quantity > product.quantity:
            raise ValueError(f"Quantity not available for {product.name}.")
        self.cart_items.append(Product(product.name, product.price, quantity))

    def total_value(self):
        return sum(item.total_value() for item in self.cart_items)

    def show_cart(self):
        if not self.cart_items:
            print("The cart is empty.")
        for item in self.cart_items:
            item.display_info()
