print('''
    (  )   (   )  )
     ) (   )  (  (
     ( )  (    ) )
     _____________
    <_____________> ___
    |             |/ _ \
    |               | | |
    |               |_| |
 ___|             |\___/
/    \___________/    \
\_____________________/
''')
MENU = {
    "espresso": {
        "ingredients": {
            "water": 100,
            "coffee": 50
        },
        "cost": 1.5
    },

    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 75
        },
        "cost": 2.5
    },

    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 75
        },
        "cost": 3.5
    }
}

resources = {
    "water": 500,
    "milk": 300,
    "coffee": 200
}

money = 0
machine_on = True
while machine_on:
    user_choice = input(
        "\nWhat would you like? (espresso/latte/cappuccino): "
    ).lower()
    if user_choice == "off":
        machine_on = False
    elif user_choice == "report":
        print("\n----- RESOURCES -----")
        for ingredient, amount in resources.items():
            unit = "g" if ingredient == "coffee" else "ml"
            print(f"{ingredient.title()}: {amount}{unit}")
        print(f"Money: ${money}")
    elif user_choice in MENU:
        drink = MENU[user_choice]
        ingredients = drink["ingredients"]
        cost = drink["cost"]
        # Check available resources
        for ingredient, amount in ingredients.items():
            if resources[ingredient] < amount:
                print(f"Sorry, not enough {ingredient}.")
                break
        else:
            # Process coins
            print("\nPlease insert coins.")
            quarters = int(input("How many quarters?: "))
            dimes = int(input("How many dimes?: "))
            nickles = int(input("How many nickles?: "))
            pennies = int(input("How many pennies?: "))
            total = (
                quarters * 0.25
                + dimes * 0.10
                + nickles * 0.05
                + pennies * 0.01
            )
            print(f"Money inserted: ${total:.2f}")
            # Check transaction
            if total < cost:
                print("Sorry that's not enough money. Money refunded.")
            else:
                change = round(total - cost, 2)
                if change > 0:
                    print(f"Here is ${change:.2f} in change.")
                money += cost
                # Deduct ingredients
                for ingredient, amount in ingredients.items():
                    resources[ingredient] -= amount
                print(f"Here is your {user_choice}. Enjoy!")
    else:
        print("Invalid choice!")