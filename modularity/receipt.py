class Receipt:

    def __init__(self, order):
        self.order = order

    def display(self):
        subtotal = self.order.calculate_subtotal()
        discount = self.order.calculate_discount()
        total = self.order.calculate_total()

        print("\n" + "=" * 60)
        print("                 JHON'S FAST FOOD")
        print("              OFFICIAL RECEIPT")
        print("=" * 60)

        print(
            f"{'ITEM':<22}"
            f"{'QTY':>5}"
            f"{'PRICE':>12}"
            f"{'TOTAL':>14}"
        )

        print("-" * 60)

        for order_item in self.order.items:
            print(
                f"{order_item.item:<22}"
                f"{order_item.quantity:>5}"
                f"₱{order_item.price:>10.2f}"
                f"₱{order_item.calculate_total():>12.2f}"
            )

        print("-" * 60)
        print(f"{'SUBTOTAL:':>45} ₱{subtotal:>10.2f}")
        print(f"{'DISCOUNT:':>45} ₱{discount:>10.2f}")
        print(f"{'TOTAL:':>45} ₱{total:>10.2f}")

        print("=" * 60)

        if discount > 0:
            print("       Congratulations! You received 10% OFF!")
        else:
            print("     Spend ₱1,000 or more to get 10% OFF!")

        print("=" * 60)
        print("           THANK YOU FOR ORDERING!")
        print("              PLEASE COME AGAIN!")
        print("=" * 60)