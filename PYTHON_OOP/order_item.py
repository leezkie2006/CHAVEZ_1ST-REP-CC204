class OrderItem:

    def __init__(self, item, quantity, price):
        self.item = item
        self.quantity = quantity
        self.price = price

    def calculate_total(self):
        return self.price * self.quantity