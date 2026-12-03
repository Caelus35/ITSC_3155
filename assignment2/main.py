import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()




def main():
    ###  write the rest of the codes ###
    is_on=True
    while is_on:
        choice=input("What would you like? (small/ medium/ large/ off/ report): ")
        if(choice=="off"):
            is_on=False
        elif(choice=="report"):
            print(f"Bread: {resources['bread']} slice(s)")
            print(f"Ham: {resources['ham']} slice(s)")
            print(f"Cheese: {resources['cheese']} pound(s)")
        elif choice in recipes:
            order=recipes[choice]
            if sandwich_maker_instance.check_resources(order["ingredients"]):
                coins=cashier_instance.process_coins()
                if cashier_instance.transaction_result(coins, order["cost"]):
                    sandwich_maker_instance.make_sandwich(choice, order["ingredients"])
        else:
            print("invalid input")

if __name__=="__main__":
    main()
