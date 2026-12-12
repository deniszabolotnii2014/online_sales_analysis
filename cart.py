from product import Product

class Cart:
    def __init__(self):
        self.cart_items: list[dict] = []

    def add_item(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Cantitatea adăugată în coș trebuie să fie pozitivă.")
        if quantity > product.quantity:
            raise ValueError(f"Stoc insuficient pentru '{product.name}'.")

        for item in self.cart_items:
            if item["product"].name.lower() == product.name.lower():
                item["quantity"] += quantity
                return

        self.cart_items.append({"product": product, "quantity": quantity})

    def calculate_total(self) -> float:
        return sum(
            item["product"].price * item["quantity"] for item in self.cart_items
        )

    def display_cart(self) -> None:
        if not self.cart_items:
            print("Coșul este gol.")
            return
        print("=== Conținutul coșului ===")
        for item in self.cart_items:
            prod = item["product"]
            qty = item["quantity"]
            subtotal = prod.price * qty
            print(
                f"- {prod.name}: {qty} buc. x {prod.price:.2f} = {subtotal:.2f}"
            )
        print(f"Total de plată: {self.calculate_total():.2f}")