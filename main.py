"""
Project Title : Supermarket Billing & Inventory System
Language      : Python
DSA Concepts  : Linked List, Searching, Sorting
Type          : Console-based, Menu-driven
"""

import os
import sys

# ===================== NODE CLASS =====================
class ProductNode:
    def __init__(self, product_id, name, price, quantity):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.next = None


# ===================== LINKED LIST CLASS =====================
class Inventory:
    def __init__(self):
        self.head = None

    # ---------- ADD PRODUCT ----------
    def add_product(self, product_id, name, price, quantity):
        # Check for duplicate ID
        if self.search_by_id(product_id):
            print("Error: Product ID already exists!")
            return False

        new_node = ProductNode(product_id, name, price, quantity)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        print("\nProduct added successfully!")
        return True

    # ---------- DISPLAY INVENTORY ----------
    def display_inventory(self):
        if self.head is None:
            print("\nInventory is empty!")
            return

        print("\n" + "=" * 65)
        print(f"{'ID':<8}{'Name':<25}{'Price':<12}{'Quantity':<10}")
        print("-" * 65)

        current = self.head
        while current:
            print(f"{current.id:<8}{current.name:<25}{current.price:<12.2f}{current.quantity:<10}")
            current = current.next

        print("=" * 65)

    # ---------- SEARCH BY ID (Linear Search) ----------
    def search_by_id(self, product_id):
        current = self.head
        while current:
            if current.id == product_id:
                return current
            current = current.next
        return None

    # ---------- SEARCH BY NAME (Linear Search - Case Insensitive) ----------
    def search_by_name(self, key):
        key = key.lower()
        found = False
        current = self.head

        print("\n--- Search Results ---")
        while current:
            if key in current.name.lower():
                print(f"ID: {current.id} | Name: {current.name} | "
                      f"Price: {current.price:.2f} | Qty: {current.quantity}")
                found = True
            current = current.next

        if not found:
            print(f'No product found matching "{key}"')

    # ---------- BUBBLE SORT BY PRICE ----------
    def sort_by_price(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:
                if current.price > current.next.price:
                    # Swap data
                    current.id, current.next.id = current.next.id, current.id
                    current.name, current.next.name = current.next.name, current.name
                    current.price, current.next.price = current.next.price, current.price
                    current.quantity, current.next.quantity = current.next.quantity, current.quantity
                    swapped = True
                current = current.next

        print("\nInventory sorted by Price (Low → High)")

    # ---------- BUBBLE SORT BY NAME ----------
    def sort_by_name(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:
                if current.name.lower() > current.next.name.lower():
                    current.id, current.next.id = current.next.id, current.id
                    current.name, current.next.name = current.next.name, current.name
                    current.price, current.next.price = current.next.price, current.price
                    current.quantity, current.next.quantity = current.next.quantity, current.quantity
                    swapped = True
                current = current.next

        print("\nInventory sorted by Name (A → Z)")

    # ---------- BUBBLE SORT BY QUANTITY ----------
    def sort_by_quantity(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:
                if current.quantity > current.next.quantity:
                    current.id, current.next.id = current.next.id, current.id
                    current.name, current.next.name = current.next.name, current.name
                    current.price, current.next.price = current.next.price, current.price
                    current.quantity, current.next.quantity = current.next.quantity, current.quantity
                    swapped = True
                current = current.next

        print("\nInventory sorted by Quantity (Low → High)")

    # ---------- UPDATE PRODUCT ----------
    def update_product(self, product_id, new_price, new_quantity):
        product = self.search_by_id(product_id)
        if product is None:
            print("Product not found!")
            return False

        product.price = new_price
        product.quantity = new_quantity
        print("Product updated successfully!")
        return True

    # ---------- DELETE PRODUCT ----------
    def delete_product(self, product_id):
        if self.head is None:
            print("Inventory is empty!")
            return False

        # If head node is to be deleted
        if self.head.id == product_id:
            self.head = self.head.next
            print("Product deleted successfully!")
            return True

        current = self.head
        while current.next:
            if current.next.id == product_id:
                current.next = current.next.next
                print("Product deleted successfully!")
                return True
            current = current.next

        print("Product not found!")
        return False


# ===================== UTILITY FUNCTIONS =====================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def pause():
    input("\nPress Enter to continue...")


# ===================== BILLING FUNCTION =====================
def generate_bill(inventory):
    if inventory.head is None:
        print("\nNo products available for billing!")
        return

    print("\n========== GENERATE BILL ==========")
    customer = input("Enter Customer Name: ").strip()

    print(f"\n{'ID':<8}{'Product':<25}{'Price':<10}{'Qty':<10}{'Amount':<12}")
    print("-" * 65)

    total = 0.0
    more = True

    while more:
        try:
            product_id = int(input("\nEnter Product ID: "))
        except ValueError:
            print("Invalid ID!")
            continue

        product = inventory.search_by_id(product_id)
        if product is None:
            print("Product not found!")
            continue

        print(f"Available Quantity: {product.quantity}")
        try:
            qty = int(input("Enter Quantity to buy: "))
        except ValueError:
            print("Invalid quantity!")
            continue

        if qty <= 0:
            print("Quantity must be greater than 0!")
            continue
        if qty > product.quantity:
            print(f"Insufficient stock! Only {product.quantity} available.")
            continue

        amount = product.price * qty
        total += amount
        product.quantity -= qty   # Deduct stock

        print(f"{product.id:<8}{product.name:<25}{product.price:<10.2f}{qty:<10}{amount:<12.2f}")

        choice = input("\nAdd more items? (y/n): ").strip().lower()
        more = (choice == 'y')

    print("\n" + "=" * 65)
    print(f"Customer Name : {customer}")
    print(f"TOTAL AMOUNT  : ₹ {total:.2f}")
    print("=" * 65)
    print("Thank you for shopping with us!")


# ===================== MAIN MENU =====================
def show_menu():
    print("\n")
    print("╔══════════════════════════════════════════════════╗")
    print("║     SUPERMARKET BILLING & INVENTORY SYSTEM       ║")
    print("╠══════════════════════════════════════════════════╣")
    print("║  1. Add Product                                  ║")
    print("║  2. Display Inventory                            ║")
    print("║  3. Search Product (by Name)                     ║")
    print("║  4. Sort Inventory                               ║")
    print("║  5. Update Product                               ║")
    print("║  6. Delete Product                               ║")
    print("║  7. Generate Bill                                ║")
    print("║  8. Exit                                         ║")
    print("╚══════════════════════════════════════════════════╝")


def sort_menu(inventory):
    print("\n--- Sort Options ---")
    print("1. Sort by Price")
    print("2. Sort by Name")
    print("3. Sort by Quantity")
    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Invalid choice!")
        return

    if ch == 1:
        inventory.sort_by_price()
    elif ch == 2:
        inventory.sort_by_name()
    elif ch == 3:
        inventory.sort_by_quantity()
    else:
        print("Invalid choice!")


# ===================== MAIN PROGRAM =====================
def main():
    inventory = Inventory()

    # Pre-load sample products
    inventory.add_product(101, "Milk 1L", 55.00, 50)
    inventory.add_product(102, "Bread", 40.00, 30)
    inventory.add_product(103, "Eggs (12 pcs)", 70.00, 40)
    inventory.add_product(104, "Rice 5kg", 320.00, 25)
    inventory.add_product(105, "Sugar 1kg", 45.00, 60)

    while True:
        clear_screen()
        show_menu()

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            pause()
            continue

        if choice == 1:
            print("\n--- Add New Product ---")
            try:
                pid = int(input("Enter Product ID     : "))
                name = input("Enter Product Name   : ").strip()
                price = float(input("Enter Price          : "))
                qty = int(input("Enter Quantity       : "))
                inventory.add_product(pid, name, price, qty)
            except ValueError:
                print("Invalid input!")
            pause()

        elif choice == 2:
            inventory.display_inventory()
            pause()

        elif choice == 3:
            key = input("\nEnter product name to search: ").strip()
            inventory.search_by_name(key)
            pause()

        elif choice == 4:
            sort_menu(inventory)
            inventory.display_inventory()
            pause()

        elif choice == 5:
            try:
                pid = int(input("\nEnter Product ID to update: "))
                product = inventory.search_by_id(pid)
                if product:
                    print(f"Current → Name: {product.name} | Price: {product.price:.2f} | Qty: {product.quantity}")
                    new_price = float(input("Enter new Price     : "))
                    new_qty = int(input("Enter new Quantity  : "))
                    inventory.update_product(pid, new_price, new_qty)
                else:
                    print("Product not found!")
            except ValueError:
                print("Invalid input!")
            pause()

        elif choice == 6:
            try:
                pid = int(input("\nEnter Product ID to delete: "))
                inventory.delete_product(pid)
            except ValueError:
                print("Invalid input!")
            pause()

        elif choice == 7:
            generate_bill(inventory)
            pause()

        elif choice == 8:
            print("\nThank you for using the system. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice! Please try again.")
            pause()


if __name__ == "__main__":
    main()