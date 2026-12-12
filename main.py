from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Gaming laptop", 899.99, 3))
    manager.add_product(Product("Wireless mouse", 19.99, 30))
    manager.add_product(Product("Mechanical keyboard", 49.99, 20))
    manager.add_product(Product("27-inch monitor", 179.99, 8))


if __name__ == "__main__":
    main()
