class Menu:

    def __init__(self):
        self.items = {
            "Chicken Burger": 99.00,
            "Cheese Burger": 119.00,
            "Chicken Meal": 159.00,
            "French Fries": 69.00,
            "Spaghetti": 89.00,
            "Fried Chicken": 129.00,
            "Soft Drink": 49.00,
            "Iced Tea": 39.00,
            "Ice Cream": 59.00
        }

    def display(self):
        print("=" * 50)
        print("              JHON'S FAST FOOD")
        print("                  FULL MENU")
        print("=" * 50)
        print(f"{'NO.':<5} {'ITEM':<25} {'PRICE':>10}")
        print("-" * 50)

        for number, (item, price) in enumerate(
                self.items.items(), start=1):
            print(
                f"{number:<5}"
                f"{item:<25}"
                f"₱{price:>8.2f}"
            )

        print("=" * 50)

    def get_item(self, choice):
        item_list = list(self.items.keys())

        if 1 <= choice <= len(item_list):
            return item_list[choice - 1]

        return None

    def get_price(self, item):
        return self.items[item]