class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self) -> None:
        total_value = self.price * self.quantity
        print(
            f"Produs: {self.name} | Preț: {self.price:.2f} | "
            f"Cantitate: {self.quantity} | Valoare stoc: {total_value:.2f}"
        )

def update_quantity(self, new_quantity: int) -> None:
    if new_quantity < 0:
        raise ValueError("Cantitatea nu poate fi negativă.")
    self.quantity = new_quantity