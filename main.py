import random
from cart import Cart
from product import Product
from product_manager import ProductManager

def main() -> None:
    manager = ProductManager()
    manager.add_product(Product("Laptop", 4500.0, 3))
    manager.add_product(Product("Mouse wireless", 150.0, 10))
    manager.add_product(Product("Tastatură mecanică", 600.0, 5))

    manager.display_products()
    manager.display_total_value()

    cart = Cart()
    selected_products = random.sample(manager.products, 3)
    for prod in selected_products:
        cart.add_item(prod, 1)

    cart.display_cart()


if __name__ == "__main__":
    main()
    