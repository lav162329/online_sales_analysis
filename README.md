# online_sales_analysis

A Python project for analyzing sales data in an online store.
An exercise in Git, GitHub and object-oriented programming.

## Classes

| Class | File | Attributes | Methods |
|---|---|---|---|
| `Product` | `product.py` | `name`, `price`, `quantity` | `display_info`, `update_quantity`, `total_value` |
| `ProductManager` | `product_manager.py` | `products` | `add_product`, `show_products`, `total_value`, `remove_product` |
| `Cart` | `cart.py` | `cart_items` | `add_product`, `total_value`, `show_cart` |

## Features

- add, display, update and remove products
- calculate the total inventory value
- shopping cart with the amount to pay

## Usage

    python3 main.py

The program adds products, puts three randomly chosen ones in the cart and prints the amount to pay.
