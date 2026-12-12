from product import Product
from product_manager import ProductManager

def main() -> None:
    manager = ProductManager()
    manager.add_product(Product("Laptop", 4500.0, 3))
    manager.add_product(Product("Mouse wireless", 150.0, 10))
    manager.add_product(Product("Tastatură mecanică", 600.0, 5))

    manager.display_products()
    manager.display_total_value()

if __name__ == "__main__":
    main()
    