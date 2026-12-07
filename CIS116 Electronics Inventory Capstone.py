"""
CIS116 Homework 5 Capstone Proposal

Python Application Capstone 13

Team Members: Noah Sharp, Caleb Breymeyer, Bryce Bishop

GitHub Usernames: nacsharp, Cbreymeyer, Yshtell

Project name: Electronics Inventory Capstone

"""

def view_components(component_ID):
    print("ID\tItem\t\t\tStock")
    for key in component_ID.keys():
        temp = component_ID[key]
        print(f"{key:<0}\t{temp['Item']:<21}\t{temp['Stock']}")


def add_component(inventory):
    add_comp = input("What is the compnent's ID number you are trying to check in or restock? ").upper()
    #add_comp = input("What component would you like to add or check in?")
    
    if add_comp in inventory:
        #item_id = input("What is the items ID?").upper()
        add_num = int(input("How many are you returning or restocking? "))
        inventory[add_comp]["Stock"] += add_num
        #inventory[item_id]["Stock"] += add_num

    #add_num = int(input("How many are there that you are adding?"))

    #inventory[]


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
    
    component_ID ={
        'E1' : {'Item': '100 Ohm Resistor', 'Stock': 10},
        'E2' : {'Item': '500 Ohm Resistor', 'Stock': 5},
        'E3' : {'Item': '1 KOhm Resistor', 'Stock': 20},
        'E4' : {'Item': '5 KOhm Resistor', 'Stock': 15},
        'E5' : {'Item': '10 KOhm Resistor', 'Stock': 1},
        'E6' : {'Item': '20 KOhm Resistor', 'Stock': 0},
        'E7' : {'Item': '1 KOhm Potentiometer', 'Stock': 30},
        'E8' : {'Item': '5 KOhm Potentiometer', 'Stock': 25},
        'E9' : {'Item': '10 KOhm Potentiometer', 'Stock': 10},
        'E10' : {'Item': 'Extra Short Black wire', 'Stock': 35},
        'E11' : {'Item': 'Short Orange wire', 'Stock': 40},
        'E12' : {'Item': 'Medium Red wire', 'Stock': 50},
        'E13' : {'Item': 'Long Green wire', 'Stock': 50},
        'E14' : {'Item': 'Extra Long Yellow wire', 'Stock': 60}
  
        }
    #user_choice = int(input("Choose an option(Example: 4)"))

    #while user_choice != 1 and user_choice !=2 and user_choice != 3 and user_choice != 4 and user_choice != 5 and user_choice != 6 and user_choice != 7:
        #user_choice = input("Please enter a number tied to an option that is given")

    #user_choice = int(user_choice)
    user_choice = 0
    while user_choice != 7:
        display()
        user_choice = int(input("Choose an option(Example: 4):"))

        if user_choice == 1:
            view_components(component_ID)

        elif user_choice == 2:
            add_component(component_ID)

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
