from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop", 899.99, 5))
    manager.add_product(Product("Mouse", 19.99, 40))
    manager.add_product(Product("Keyboard", 49.99, 25))
    manager.add_product(Product("Monitor", 179.99, 10))

    manager.show_products()
    print(f"Total inventory value: {manager.total_value():.2f} EUR")


if __name__ == "__main__":
    main()
