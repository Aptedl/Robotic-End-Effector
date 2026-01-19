import csv
import random

def complete_order(userid, product_list):
    """
    Made by: Rehaan Devji (devjir1)
    Totals an order, applies discount, calculates tax, prints a formatted receipt,
    and writes a new line to orders.csv.

    Parameters: userid (str), product_list: 2D list with format [[name of product, price]]

    Doesn't return
    """

    #Calculates the subtotal by looping through each item in the product_list and appending its price to the prices list, then takes the sum of that list
    prices = []
    for p in product_list:
        prices.append(p[1])
    subtotal = sum(prices)

    #Generate a random discount %, then apply that amount
    discount_percent = random.randint(5, 50)
    discount_amount = subtotal * (discount_percent / 100)
    subtotal_after_discount = subtotal - discount_amount

    #Take the subtotal after discount, find the tax amount, and add that to the subtotal to get the final total
    TAX_RATE = 0.13
    tax_amount = subtotal_after_discount * TAX_RATE
    final_total = subtotal_after_discount + tax_amount

    #Print the receipt:
    print("\n" + "="*50)
    print(f"{'WAREHOUSE ORDER RECEIPT':^50}")
    print("="*50)
    print(f"Customer: {userid}")
    print("-"*50)

    # Print product list with right-justified price columns
    for name, price in product_list:
        print(f"{name:<30} ${float(price):>7.2f}")#The < symbol means 'left-justify with this many spaces to the right.' The > symbol means 'right-justify with this many spaces to the left'
                                                  #Since the prices are right-justified with the same amount of padding, they will always line up. If you changed the right padding, only the number and
                                                  #not the $ symbol will move to the right

    print("-"*50)
    print(f"{'Subtotal:':<30} ${subtotal:>7.2f}")
    print(f"Discount ({discount_percent}%):".ljust(30) + f" -${discount_amount:>6.2f}")#The ljust function does essentially the same thing as the ':<(#)', it creates a left-justified string with
                                                                                       #the number of spaces entered minus the length of the string. 
    print(f"{'Tax (13%):':<30} ${tax_amount:>7.2f}")
    print("="*50)
    print(f"{'FINAL TOTAL:':<30} ${final_total:>7.2f}")
    print("="*50)

    #Write the order to users.csv
    order_line = [userid, f"{final_total:.2f}"]
    for item in product_list:
        order_line.append(item[0])

    with open("orders.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(order_line)

    #Count how many orders the user has made
    order_count = 0
    with open("orders.csv", "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == userid: #If this user made an order, then up the order count by 1. If it's not them, then ignore it.
                order_count += 1

    print(f"User {userid} have placed {order_count} order(s) so far.\n")