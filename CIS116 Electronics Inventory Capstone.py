"""
CIS116 Homework 5 Capstone Proposal

Python Application Capstone 13

Team Members: Noah Sharp, Caleb Breymeyer, Bryce Bishop

GitHub Usernames: nacsharp, Cbreymeyer, Yshtell

Project name: Electronics Inventory Capstone

Assisted by TA

"""
import json

def view_components(component_ID): #Function to allow viewing of the entire inventory
    print("ID\tItem\t\t\tStock")#Shows the columns of what is in the inventory

    for key in component_ID.keys(): # For loop to print out all the items in the dictionary
        temp = component_ID[key]
        print(f"{key:<0}\t{temp['Item']:<21}\t{temp['Stock']}") #Prints the items


def add_component(inventory):#Function to add items to inventory
    add_comp = input("What is the compnent's ID number you are trying to check in or restock? ").upper()#Takes in inventory ID to look at and uppercases it so that it is not case sensitive

    
    if add_comp in inventory:#Checks if it is in the inventory
        add_num = int(input("How many are you returning or restocking? ")) #Asks how many are being restocked
        inventory[add_comp]["Stock"] += add_num #Adds that number to the item



def check_out_component(inventory):#Function to check out a component
    check_comp = input("What is the component's ID number you are trying to check out? ").upper() #Not case sensitive, takes in ID

    if check_comp in inventory:#If statment to check if its in dictionary
        check_num = int(input("How many components are you checking out? "))

        if check_num <= 0:#Checks if number entered is greater than 0
            print("Please enter a valid amount.")

        elif check_num <= inventory[check_comp]["Stock"]: #Checks if the stock is greater than or equal to the number being asked
            inventory[check_comp]["Stock"] -= check_num #Subtracts number from current stock
            print("Components successfully checked out.")
            print("Remaining stock:", inventory[check_comp]["Stock"])

        else:#If there are not enough items in stock
            print("There are not enough components in stock.")

    else:#Invalid ID
        print("Component ID not found.")


def return_component(inventory): # Return components function
    return_comp = input("What is the component's ID number you are trying to return? ").upper() #Asks for ID not case sensitive

    if return_comp in inventory:#Checks if the id is in the inventory
        return_num = int(input("How many components are you returning? "))#Asks how many are being added to stock

        if return_num > 0:# If statment to check a number greater than 0 was entered
            inventory[return_comp]["Stock"] += return_num #Adds number to current stick
            print("Components successfully returned.")
            print("Current stock:", inventory[return_comp]["Stock"]) #Prints current stock

        else:# makes sure that a valid number was entered
            print("Please enter a valid amount.")

    else:#Makes sure a valid Id was entered
        print("Component ID not found.")


def search():
    print()


def low_stock_alerts():
    print()


def display():#Function display the options to choose from
    for i in range(25):# Creates border
        print("=", end="")

    print("\nELECTRONICS INVENTORY") #Title

    for i in range(25): #Creates lower border
        print("=", end="")
    print()

    print("1. View all components\n2. Add a new component\n3. Checkout components\n4. Return components\n5. Search inventory\n6. View low-stock alerts\n7. Save and exit")#Prints out options


def main():# Main function
    
    try:#Will try to open a file if it exists if not will create it. Also updates it everytime it is opened

        with open("Inventory.json", "r") as file:
            Inventory = json.load(file)
            component_ID = Inventory
    except:#Dictionary to use in code

        component_ID = {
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

    user_choice = 0
    while user_choice != 7: #State machine to run for user choices
        display()
        user_choice = int(input("Choose an option(Example: 4):"))

        if user_choice == 1: #Calls view component function
            view_components(component_ID)

        elif user_choice == 2: #calls add components function
            add_component(component_ID)

        elif user_choice == 3: #Calls check out function
            check_out_component(component_ID)

        elif user_choice == 4: #Calls return component function
            return_component(component_ID)

        elif user_choice == 5: #calls the search function
            search()

        elif user_choice == 6: #Calls the low stock  alerts funciton
            low_stock_alerts()

        elif user_choice == 7: #Quits program and saves the dictionary in a json file
            print("Thank you for using the Electronics inventory system")
            with open("Inventory.json", "w") as file:
                json.dump(component_ID, file)
        else:#Catches numbers not entered in the range
            print("That is not within the options")

main()#Calls main to start main program
