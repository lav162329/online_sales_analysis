import random

from cart import Cart
from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Gaming laptop", 899.99, 3))
    manager.add_product(Product("Wireless mouse", 19.99, 30))
    manager.add_product(Product("Mechanical keyboard", 49.99, 20))
    manager.add_product(Product("27-inch monitor", 179.99, 8))
    manager.add_product(Product("Headphones", 39.99, 15))

    cart = Cart()
    for product in random.sample(manager.products, 3):
        cart.add_product(product)

    print("\nCart contents:")
    cart.show_cart()
    print(f"Total to pay: {cart.total_value():.2f} EUR")


if __name__ == "__main__":
    main()
