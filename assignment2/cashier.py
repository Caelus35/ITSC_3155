class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        ###
        print("Insert coins.")
        total=int(input("how many large dollars?: "))*1.00
        total += int(input("how many half dollars?: "))*.50
        total += int(input("how many quarters?: "))*.25
        total += int(input("how many nickels?: "))*.05 
        return total

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        ##
        if coins >= cost:
            change=round(coins-cost, 2)
            print(f"Change is ${change}.")
            return True
        else:
            print("Not enough money.")
            return False
