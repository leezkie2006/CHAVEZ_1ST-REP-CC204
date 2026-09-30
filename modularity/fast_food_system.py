from menu import Menu
from order import Order
from receipt import Receipt


class FastFoodSystem:

    def __init__(self):
        self.menu = Menu()
        self.order = Order()

    def display_welcome(self):
        print("=" * 50)
        print("        WELCOME TO JHON'S FAST FOOD!")
        print("=" * 50)

    def ask_to_start(self):
        while True:
            answer = input(
                "\nWould you like to place an order? (yes/no): "
            ).lower()

            if answer == "yes":
                return True

            elif answer == "no":
                return False

            else:
                print("Invalid input! Please enter yes or no.")

    def take_order(self):
        while True:
            self.menu.display()

            try:
                choice = int(input("\nEnter item number: "))

                selected_item = self.menu.get_item(choice)

                if selected_item is None:
                    print("Invalid item number. Please try again.")
                    continue

                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

                price = self.menu.get_price(selected_item)

                self.order.add_item(
                    selected_item,
                    quantity,
                    price
                )

                print(
                    f"\nAdded: {quantity} x {selected_item}"
                )

            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue

            another_order = input(
                "\nDo you want to order another item? (yes/no): "
            ).lower()

            if another_order == "no":
                break

            elif another_order == "yes":
                continue

            else:
                print("Invalid response. Order will end.")
                break

    def run(self):
        self.display_welcome()

        self.menu.display()

        if not self.ask_to_start():
            print("\nThank you for visiting Jhon's Fast Food!")
            print("Have a great day!")
            return

        self.take_order()

        if self.order.is_empty():
            print("\nNo orders were placed.")
            print("Thank you for visiting Jhon's Fast Food!")
            return

        receipt = Receipt(self.order)
        receipt.display()