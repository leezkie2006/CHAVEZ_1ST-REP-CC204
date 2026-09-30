from order_item import OrderItem


class Order:

    def __init__(self):
        self.items = []

    def add_item(self, item, quantity, price):
        order_item = OrderItem(item, quantity, price)
        self.items.append(order_item)

    def calculate_subtotal(self):
        subtotal = 0

        for order_item in self.items:
            subtotal += order_item.calculate_total()

        return subtotal

    def calculate_discount(self):
        subtotal = self.calculate_subtotal()

        if subtotal >= 1000:
            return subtotal * 0.10

        return 0

    def calculate_total(self):
        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount()

        return subtotal - discount

    def is_empty(self):
        return len(self.items) == 0