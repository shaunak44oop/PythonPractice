# Coffee Machine Program


MENU = {
    "espresso" : {"cost" : 2.5, "ingredients" : {"Water" : 150, "Coffee" : 150}},
    "latte" : {"cost" : 1.5, "ingredients" : {"Water" : 150, "Milk" : 150, "Coffee" : 100}},
    "cappuccino" : {"cost" : 2.0, "ingredients" : {"Water" : 100, "Milk" : 150, "Coffee" : 150}}
}

resources = {
    "Water" : {"Value" : 500, "Unit" : "ml"},
    "Milk" : {"Value" : 500, "Unit" : "ml"},
    "Coffee" : {"Value" : 250, "Unit" : "g"},
    "Money" : {"Value" : 0, "Unit" : "$"}
}

def print_report():
    for resource in resources:
        print(f"{resource} : {resources[resource]["Value"]}{resources[resource]["Unit"]}")
   

def check_resources(drink):
    for item in MENU[drink]["ingredients"]:
        if MENU[drink]["ingredients"][item]>resources[item]["Value"]:
            print(f"Sorry, there isn't enough {item}")
            return False
    return True

def process_coins():
    quarters = int(input("Enter the number of quarters: "))
    dimes = int(input("Enter the number of dimes: "))
    nickels = int(input("Enter the number of nickels: "))
    pennies = int(input("Enter the number of pennies: "))
    total_value = 0.25*quarters + 0.01*dimes + 0.05*nickels + 0.01*pennies
    return total_value
   

def check_transaction(drink, payment):
    drink_cost = MENU[drink]["cost"]
    if payment<drink_cost:
        print("Sorry, there isn't enough money")
        return False
    elif payment>drink_cost:
        change=payment-drink_cost
        print(f"Here is your change: {change}")
    resources["Money"]["Value"]+=drink_cost
    return True
   

def make_coffee(drink):
    for item in MENU[drink]["ingredients"]:
        resources[item]["Value"]-=MENU[drink]["ingredients"][item]
    print(f"Here is your {drink}. Enjoy! ☕")


    

def coffee_machine():
    """Main function to run the coffee machine program."""
    is_on = True
    while is_on:
        print("Enter <off> to stop the coffee Machine. Enter <report> to generate report.")
        choice = input("What would you like? (espresso "+str(MENU["espresso"]["cost"])+"$ / latte "+str(MENU["latte"]["cost"])+
                       "$ / cappuccino "+str(MENU["cappuccino"]["cost"])+"$): ").lower()
        if choice == "off":
            is_on = False
        elif choice == "report":
            print_report()
        elif choice in MENU:
            if check_resources(choice):
                payment = process_coins()
                if check_transaction(choice, payment):
                    make_coffee(choice)
        else:
            print("Invalid choice. Please select from espresso, latte, or cappuccino.")

# Run the coffee machine
coffee_machine()
