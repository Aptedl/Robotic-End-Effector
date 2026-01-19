import csv


def customer_summary(userid):
    '''
    Made by: Daniel Plotko (plotkod)
    prints a summary of a customer's orders
    The parameter userid is a string representing the user's id
    The function does not return anything'''

    underline = "\033[4m" # variable for underline formatting
    reset = "\033[0m"
    print(f"User id:".ljust(30) + f"{userid:>7}")


    users = []
    with open("orders.csv") as orders: # opens the orders csv file
        info = csv.reader(orders)
        for row in info: # reads each row and adds it to a list
            users.append(row)

    total_orders = 0
    grab_orders = []
    for i in range(len(users)): # grabs all orders for the specified user id
        if users[i][0] == userid:
            total_orders += 1
            grab_orders.append(users[i])
    print(f"Total Orders Placed:".ljust(30) + f"{total_orders:>7}")#ljust creates the spaces after the initial text (so all lines have the same number of spaces), the > puts the same number of spaces after each line

    total_spent = 0.0
    for i in range(len(grab_orders)): # calculates the total spent by the user
        total_spent += float(grab_orders[i][1])

    print(f"Total Spent:".ljust(30) + f"${total_spent:>7.2f}")
    print(f"==========================================\n{underline}Order History:{reset}")

    products = []
    for i in range(len(grab_orders)): # creates a list of all products ordered by the user
        for j in range(2,len(grab_orders[i])):
            if grab_orders[i][j] not in products and grab_orders[i][j] != "":
                products.append(grab_orders[i][j])

    product_counts = [0] * len(products)
    for i in range(len(grab_orders)): # counts the number of each product ordered
        for j in range(2, len(grab_orders[i])):
            p = grab_orders[i][j] # current product
            position = -1
            for k in range(len(products)):
                if products[k] == p: # finds the position of the product in the products list
                    position = k
            if position != -1:
                product_counts[position] += 1
    for i in range(len(products)):
        if product_counts[i] != 1:
            print(f"{products[i]}:".ljust(30) + f"{product_counts[i]:>7}")
        else:
            print(f"{products[i]}:".ljust(30) + f"{product_counts[i]:>7}")