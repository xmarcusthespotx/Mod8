from datetime import datetime
import numpy as np
# STEP 4 building shopping cart class
class ShoppingCart:
    # create object for customers' name and date
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []
    def add_item(self, item):
        #crosscheck if item already exists in cart
        for existing_item in self.cart_items:
            if existing_item.item_name.lower()==item.item_name.lower():
                # add quantities
                existing_item.item_quantity+=item.item_quantity
                # Update price and description
                if item.item_price!=0:
                    existing_item.item_price=item.item_price
                if item.item_description.lower()!="no description":
                    existing_item.item_description=item.item_description
                return  # Exit after merging
        #If item does not already exist
        self.cart_items.append(item)
    # remove item
    def remove_item(self, item_remove):
        found = False
        for item in self.cart_items:
            if item.item_name==item_remove:
                self.cart_items.remove(item)
                found = True
                break
        if not found:
            print("Item not found in cart")
    # modify item
    def modify_item(self, item_modify):
        found = False
        for item in self.cart_items:
            if item.item_name==item_modify.item_name:
                found = True
                if item_modify.item_description!="no description":
                    item.item_description=item_modify.item_description
                if item_modify.item_price!=0:
                    item.item_price=item_modify.item_price
                if item_modify.item_quantity!=0:
                    item.item_quantity=item_modify.item_quantity
                break
        if not found:
            print("Item not found in cart. Nothing modified.")
    # return quantity of all numbers in cart
    def get_num_items_in_cart(self):
        return sum([item.item_quantity for item in self.cart_items])
    # total cost of items in cart
    def get_cost_of_cart(self):
        return round(sum(item.item_price * item.item_quantity for item in self.cart_items))
    # outputs total of object in cart
    def print_total(self):
        print("OUTPUT SHOPPING CART")
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        total_items = self.get_num_items_in_cart()
        print(f"Number of Items: {total_items}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            cart_total = 0
            for item in self.cart_items:
                total=item.item_price * item.item_quantity
                cart_total+=total
                print(f"{item.item_name} {item.item_quantity} @ ${item.item_price} = ${total}")
            print(f"Total: ${self.get_cost_of_cart():.2f}")
    # outputs each item's description
    def print_descriptions(self):
        try:
            formatted_date=datetime.strptime(self.current_date, "%Y-%m-%d").strftime("%B %d, %Y")
        except ValueError:
            formatted_date=self.current_date  # fallback if date format is different
        print("OUTPUT ITEMS' DESCRIPTIONS")
        print(f"{self.customer_name}'s Shopping Cart - {formatted_date}")
        print("Item Descriptions")
        for item in self.cart_items:
            print(f"{item.item_name}: {item.item_description}")
# STEP 1 create an ItemToPurchase class
class ItemToPurchase:
    # initialize value using method and constructor
    def __init__(self):
        self.item_name="none"
        self.item_price=0
        self.item_quantity=0
        # add description to class
        self.item_description="no description"
    # method to calculate and display total cost
    def print_item_cost(self):
        total_cost=self.item_price*self.item_quantity
        # STEP 3 output total cost
        output_tc = print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${round(total_cost, 2)}")
        return total_cost, output_tc
    # create a dictionary
    def dict_item(self):
        return {
            "name": self.item_name,
            "price": self.item_price,
            "quantity": self.item_quantity,
            "total": round(self.item_price * self.item_quantity, 2)
        }
# STEP 2 prompt user for two items and create two objects of the ItemToPurchase class
# set up conditions to force user to give a positive valid float for item price
def valid_float(entry):
    while True:
        try:
            entry=float(input(entry))
            if entry < 0:
                print("Please enter a positive number. It can include decimals in the format XX.XX")
                continue
            return entry
        except ValueError:
            print("Invalid entry. The entry must be a number and can include decimals in the format XX.XX")
# set up conditions to force user to a positive whole number for the quantity
def valid_int(entry):
    while True:
        try:
            entry=int(input(entry))
            if entry < 0:
                print("Please enter a positive number.")
                continue
            return entry
        except ValueError:
            print("Invalid entry. The entry must be a whole number.")
def item_prompt(cart):
    item_dict=[]
    item_count=1
    # prompt user for both items data
    while True:
        print(f"Item {item_count}")
        item = ItemToPurchase()
        item.item_name = input("Enter the item name please: ")
        item.item_price = valid_float("Enter the item price please: ")
        item.item_quantity = valid_int("Enter the item quantity please: ")
        item.item_description = input("Enter the item description please: ")
        # add to cart
        cart.add_item(item)
        item_dictionary=item.dict_item()
        item_dict.append(item_dictionary)
        item_count+=1
        # ask user if they want to add more items
        add_item = input("Do you want to add another item? (yes/no): ").strip().lower()
        if add_item!='yes':
            break
    # STEP 3 calculate and display totals
    for item in cart.cart_items:
        item.print_item_cost()

# STEP 5 create print_menu
def print_menu(cart):
    menu = (
        "\nMENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit\n"
    )
    while True:
        print(menu)
        customer_option = input("Choose an option: ")
        if customer_option=='a':
            item = ItemToPurchase()
            item.item_name=input("Enter the item name please: ")
            item.item_description=input("Enter the item description please: ")
            item.item_price=valid_float("Enter the item price please: ")
            item.item_quantity=valid_int("Enter the item quantity please: ")
            cart.add_item(item)
            # ask user if they want to add more items
            add_item = input("Do you want to add another item? (yes/no): ").strip().lower()
            if add_item!='yes':
                continue
        elif customer_option=='r':
            item_name = input("Enter the name of the item to be removed: ")
            cart.remove_item(item_name)
        elif customer_option=='c':
            item = ItemToPurchase()
            item.item_name=input("Enter the name of the item to be modified: ")
            item.item_quantity=valid_int("Enter the new item quantity please: ")
            cart.modify_item(item)
        elif customer_option=='i':
            cart.print_descriptions()
        elif customer_option=='o':
            cart.print_total()
        elif customer_option=='q':
            break
        else:
            print("Invalid entry. Please choose a valid option from the menu.")

# --- Main Program Execution ---
if __name__=='__main__':
    customer_name=input("Enter the customer name please:\n")
    while True:
        date_input=input("Enter the date please (YYYY-MM-DD):\n")
        try:
            valid_date=datetime.strptime(date_input, "%Y-%m-%d")
            current_date=valid_date.strftime("%Y-%m-%d")
            formatted_date=valid_date.strftime("%B %d, %Y")
            break
        except ValueError:
            print("Invalid date. Please enter in the format YYYY-MM-DD")
    cart=ShoppingCart(customer_name, current_date)
    print(f"Customer name: {customer_name} \nToday's date: {formatted_date}")
    item_prompt(cart)
    print_menu(cart)