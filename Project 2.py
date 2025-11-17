#Author: Jonathan
#Date: 11/16/2025
#Program Name: Vending Machine

#Let's simulate a vending machine program.  This vending machine will have 6 different choices for beverages.
# This project will be built using objects for a better solution.  A beverage will be an object.
# The vending machine itself will be an object that contains beverages.  The 6 different beverages will be an
# implementation of the beverage object.  The vending machine does not ever stop.  However, it will take instructions
# from the user, just like a real vending machine will do.  Therefore, a vending machine will always prompt the user to
# select an item to vend.  The user will select a beverage and will also provide money to pay for the beverage.  If the
# beverage is selected and the correct amount is collected, then the machine will vend the beverage.  If one or both of
# these criteria are not met, your program should react accordingly to what a real machine will do.  For example, if I
# select a beverage and I do not insert money, then a real vending machine will ask me to add money.  Complete the
# program, so that a user can select a beverage, add money, and receive a beverage.  Once again, this program will not
# stop.  Also, the vending machine and beverages must be objects.

#Submission:
#Please use Python to solve the assignment above. Sync/Upload the .py file and PDF document that contains the
# screenshot(s) of your output that matches the test data to your git.  Submit the git URL.
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class VendingMachine:
    def __init__(self):
        self.items = [
            Item("Sprite", 1.50),
            Item("Orange Juice", 1.00),
            Item("Coffee", 1.00),
            Item("Ice Tea", 0.50),
            Item("Water", 1.25),
            Item("Gatorade", 2.50)
        ]

        self.money_inserted = 0.00

    def display_items(self):
        for code, item in enumerate(self.items, start=1):
            print(f"[{code}] - {item.name} (${item.price:.2f})")

    def insert_money(self, money):
        if money <= 0.00:
            raise ValueError
        self.money_inserted += money

def main():
    vending_machine = VendingMachine()
    vending_machine.display_items()
    while True:
        try:
            user_selection = int(input("Please enter the item you selected: "))
        except ValueError:
            continue
        if user_selection in range(1, len(vending_machine.items)+1):
            break
    item = vending_machine.items[user_selection-1]
    print(f"You've selected \"{item.name}\" - the price is ${item.price:.2f}")
    while vending_machine.money_inserted < item.price:
        print(f"You've inserted ${vending_machine.money_inserted:.2f} into the machine so far.")
        while True:
            try:
                money_to_insert = float(input("Please enter the amount of money you'd like to insert: "))
                vending_machine.insert_money(money_to_insert)
            except ValueError:
                continue
            else:
                break
    print(f"Thank You! Please take your \"{item.name}\".")
    print(f"The remaining change in the machine is ${vending_machine.money_inserted - item.price:.2f}.")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())














