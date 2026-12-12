from product import Product

class ProductManager:
    def __init__(self):
        self.products: list[Product] = []

    def add_product(self, product: Product) -> None:
        self.products.append(product)

    def display_products(self) -> None:
        if not self.products:
            print("Nu există produse în inventar.")
            return
        print("=== Lista produselor disponibile ===")
        for product in self.products:
            product.display_info()

    def total_inventory_value(self) -> float:
        return sum(product.price * product.quantity for product in self.products)

    def display_total_value(self) -> None:
        print(f"Valoarea totală a inventarului: {self.total_inventory_value():.2f}")