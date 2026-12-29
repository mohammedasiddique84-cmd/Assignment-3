class ShoppingCart:

    def __init__(self):
        self.quantity = 0

    def add_item(self, quantity: int) -> None:
        self.quantity += quantity

    def get_total_cost(self) -> float:
        total = self.quantity * 100

        if total > 1000:
            total = total - (total * 0.10)

        return float(total)


cart = ShoppingCart()

cart.add_item(5)
print(cart.get_total_cost())

cart.add_item(7)
print(cart.get_total_cost())