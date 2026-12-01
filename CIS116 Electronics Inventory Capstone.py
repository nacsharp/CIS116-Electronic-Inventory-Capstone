"""
CIS116 Homework 5 Capstone Proposal

Python Application Capstone 13

Team Members: Noah Sharp, Caleb Breymeyer, Bryce Bishop

GitHub Usernames: nacsharp, Cbreymeyer, Yshtell

Project name: Electronics Inventory Capstone

"""

def view_components():
    print()


def add_component():
    print()


def checkout_components():
    print()


def return_components():
    print()


def search():
    print()


def low_stock_alerts():
    print()


def display():
    for i in range(25):
        print("=", end="")

    print("\nELECTRONICS INVENTORY")

    for i in range(25):
        print("=", end="")
    print()

    print("1. View all components\n2. Add a new component\n3. Checkout components\n4. Return components\n5. Search inventory\n6. View low-stock alerts\n7. Save and exit")


def main():
    display()
    
    user_choice = input("Choose an option(Example: 4)")

    while user_choice != 1 and user_choice !=2 and user_choice != 3 and user_choice != 4 and user_choice != 5 and user_choice != 6 and user_choice != 7:
        user_choice = input("Please enter a number tied to an option that is given")

    user_choice = int(user_choice)

    while user_choice != 7:
        if user_choice == 1:
            view_components()
        elif user_choice == 2:
            add_component()
        elif user_choice == 3:
            checkout_components()
        elif user_choice == 4:
            return_components()
        elif user_choice == 5:
            search()
        elif user_choice == 6: #Option 6
            low_stock_alerts()
        else:
            print("Thank you for using the Electronics inventory system")
        
        


main()
