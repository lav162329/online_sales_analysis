import random

from cart import Cart
from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop", 899.99, 5))
    manager.add_product(Product("Mouse", 19.99, 40))
    manager.add_product(Product("Keyboard", 49.99, 25))
    manager.add_product(Product("Monitor", 179.99, 10))
    manager.add_product(Product("Headphones", 39.99, 15))

    manager.show_products()
    print(f"Total inventory value: {manager.total_value():.2f} EUR")

    cart = Cart()
    for product in random.sample(manager.products, 3):
        cart.add_product(product)

    print("\nCart contents:")
    cart.show_cart()
    print(f"Total to pay: {cart.total_value():.2f} EUR")


if __name__ == "__main__":
    main()
