"""
Names and MacID's of all contributors can be found in function docstrings.
A single file containing all P1 files.
"""


import bcrypt
import csv
import os
import random

def sign_up():
    """
    Made by: Liam Apted (aptedw)
    Creates a new warehouse account with a unique userid and password, then stores it in
    user.csv. Also ensures that passwords meet requirements (capital, lowercase, number,
    special character, at least 6 chars). It then writes the userid and an encrypted
    password (using bcrypt) in users.csv.

    Parameters:
        N/A

    Returns:
        N/A
    """

    #Make a users.csv file if it doesn't already exist:
    filename = "users.csv"
    if not os.path.exists(filename):
        with open(filename, mode="w", newline="") as file:
            pass  # just create an empty file

    # Open the file manually
    file = open(filename, mode="r")
    csvFile = csv.reader(file)
    valid = False
    credentials = []

    #Check if user id is already in users.csv:
    while valid == False:
        invalid_input = False

        userId = input("Enter the user id: ")

        for lines in csvFile:
            credentials.append(lines)

        #If the user entered something invalid, then force them to re-enter.
        for credential in credentials:
            if credential[0] == userId:
                print("Userid already in database. Please re-enter.")
                invalid_input = True

        #If the user entered something valid (i.e. a new userid), then exit the loop:
        if invalid_input == False:
            valid = True

    #Get the user to enter a password, then check it against the conditions:
    valid = False
    while valid == False:
        password = input("Enter a password: ")
        criteria = []

        if len(password) >= 6:
                criteria.append('chars')

        #Use unicode indexes to make sure there's an uppercase, lower case and number:
        for char in password:
            if 65 <= ord(char) <= 90 and "upper" not in criteria:
                criteria.append("upper")#Add the criteria that was met to the criteria list
            elif 97 <= ord(char) <= 122 and "lower" not in criteria:
                criteria.append("lower")
            elif 48 <= ord(char) <= 57 and "number" not in criteria:
                criteria.append("number")
            elif char in ["!", ".", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "[", "]"] and "special" not in criteria:#Check there's a special char.:
                criteria.append("special")

        if len(criteria) != 5:#If they don't have all 5 criteria, then it's invalid (must re-enter):
            print("Please re-enter your password so it fits the requirements.\nRequirements are: 6+ chars., upper and lowercase chars., number and special char.")
        else:
            valid = True

    #Re-open the file in append mode:
    file.close()
    file = open(filename, mode="a")

    #Encrypt the password and add it to the users.csv file:
    hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt() ).decode('utf-8')
    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([userId, hash])

    ## close the file
    file.close()

def authenticate():
    """
    Made by: Oscar Zhao (zhaoj274)
    Authenticates user sign-in info matches an existing user in users.csv

    Parameters: None

    Returns: Userid
    """

    have_acc = 'N'
    login = False
    file_name = 'users.csv'

    while(have_acc == 'N'):
        have_acc = input('\nDo you have an existing account?\nYes (Y)\nNo (N)\nResponse: ')

        if have_acc == 'N': # If user doesn't have an account, sign them up using sign_up()
            sign_up()

        elif have_acc == 'Y':
            while(login == False):
                userid = input('Please enter your userid: ')
                password = input('Please enter your password: ')

                #Open users.csv, read each line, and see if they entered the right credentials
                with open(file_name, mode='r', newline='') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        currentID, currentPass = row
                        #If the userid is the one we're looking for, and the password matches the correct one, then we know they're good
                        if userid == currentID and bcrypt.checkpw(password.encode('utf-8'), currentPass.encode('utf-8')):
                            print('Login Successful!\n')
                            return userid

                print('The information you entered does not match any existing user...\n')
        
        else:
            have_acc = 'N'#Reset have_acc to N so the loop runs again.
            print("That is not a valid option. Enter Y/N, case sensitive.")
            continue
                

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

def lookup_products(products):
    """
    Made by: Abhinav Dave (davea18)
    Reads from products.csv and returns a list of [product_name, price]
    that match the given comma-separated product names.

    Parameters:
        products (str): comma-separated list of product names

    Returns:
        list: 2D list of [[name, price], ...]
    """
    # Make a product_list from the user's input
    product_list = products.split()              # Split input by commas and put into a list

    for i in range(len(product_list)):
        product_list[i] = product_list[i].strip()   # Remove any spaces

    # Open csv file to read
    file = open("products.csv", "r")

    official_products = []

    for line in file:
        element = line.split(",")                   # Will return a 1D list [name, price] but both as strings
        name = element[0]                           # Extract name at index 0 of the 1D list
        price = float(element[1])                   # Converts the price into a float point number rather than string
        official_products.append([name, price])     # Append the name as string and price as float in the official products list

    file.close()

    # See which products the user entered are actually found.
    found_products = []

    # Check for each item in the product list (user inputted)
    for item in product_list:
        found = False                               # For now, say we haven't found the product

        for product in official_products:           # Go through official product list to see if the item matches something in there
            if product[0] == item:                  # product[0] as in the name since every element in official_products is a 1D list
                found = True
                name, price = product[0], product[1]
                found_products.append([name, price]) # Name and price of the product
                break                               # Break loop if the item is found

        if not found:
            print("Warning: Product not found.")

    return found_products

def pack_products(product_list):
    """
    Made by: Team (so everyone)
    Controls the Q-Arm to physically place products into the packing zone based on
    a scanned list. Uses manual rotation commands instead of coordinate dictionaries.

    Parameters:
        product_list (list): 2D list of [[name, price], ...]

    Output:
        Q-Arm motor commands, printed status messages.

    Return:
        None
    """
    print("\nPACKING PRODUCTS WITH Q-ARM")

    LED_GREEN = [0, 1, 0]
    LED_RED = [1, 0, 0]
    LED_BLUE = [0, 0, 1]
    i = 0

    #Iterate through each item that the user scanned in the barcode and pick it up.
    for elem in product_list:
        i += 1
        name = elem[0]
        price = elem[1]
        print(f"\n Packing item {i}: {name} (${price:.2f})")
        arm.set_led_colour(LED_BLUE)  # Blue = working
        sleep(1)

        # Lowercase for easier matching
        name = name.lower().strip()

        if name == "sponge":
            print(" Moving to sponge location...")

            arm.home()
            sleep(2)
            arm.rotate_gripper(-60)
            sleep(2)
            arm.rotate_gripper(12)
            sleep(2)
            arm.rotate_base(15)
            sleep(2)
            arm.rotate_shoulder(45)
            sleep(2)
            arm.rotate_elbow(-13)
            sleep(2)
            arm.rotate_gripper(-10000)
            sleep(2)
            arm.rotate_shoulder(-40)
            sleep(2)

            # Drop Zone
            arm.home()
            sleep(2)
            arm.rotate_base(-50)
            sleep(2)
            arm.rotate_gripper(5)
            sleep(2)

        elif name == "bottle":
            print(" Moving to bottle location...")

            arm.rotate_gripper(-50)
            sleep(2)
            arm.rotate_gripper(10)
            sleep(2)
            arm.set_arm_position([0.6, 0.085, 0.1])
            sleep(2)
            arm.rotate_gripper(-2000)
            sleep(2)
            arm.rotate_shoulder(-40)
            sleep(2)

            # Drop Zone
            arm.home()
            sleep(2)
            arm.rotate_base(-50)
            sleep(2)
            arm.rotate_gripper(5)
            sleep(2)

        elif name == "rook":
            print(" Moving to rook location...")

            arm.rotate_gripper(-50)
            sleep(2)
            arm.rotate_gripper(10)
            sleep(2)
            arm.set_arm_position([0.6, 0.02, 0.07])
            sleep(2)
            arm.rotate_gripper(-100000)
            sleep(2)
            arm.rotate_shoulder(-40)
            sleep(2)

            ## Drop Zone
            arm.home()
            sleep(2)
            arm.rotate_base(-50)
            sleep(2)
            arm.rotate_gripper(5)
            sleep(2)

        elif name == "d12":
            print(" Moving to die location...")

            arm.rotate_gripper(-50)
            sleep(2)
            arm.rotate_gripper(10)
            sleep(2)
            arm.rotate_wrist(18)
            sleep(1)
            arm.set_arm_position([0.607, -0.062, 0.059])
            sleep(2)
            arm.rotate_gripper(-2000)
            sleep(2)
            arm.rotate_shoulder(-40)
            sleep(2)

            ## Drop Zone
            arm.home()
            sleep(2)
            arm.rotate_base(-50)
            sleep(2)
            arm.rotate_gripper(5)
            sleep(2)

        elif name == "witchhat":
            print(" Moving to cone location...")

            arm.rotate_gripper(-50)
            sleep(2)
            arm.rotate_gripper(10)
            sleep(2)
            arm.rotate_wrist(13)
            sleep(1)
            arm.set_arm_position([0.607, -0.087, 0.061])
            sleep(2)
            arm.rotate_gripper(-2000)
            sleep(2)
            arm.rotate_shoulder(-40)
            sleep(2)

            ## Drop Zone
            arm.home()
            sleep(2)
            arm.rotate_base(-50)
            sleep(2)
            arm.rotate_gripper(5)
            sleep(2)

        elif name == "bowl":
            print(" Moving to bowl location...")

            # [UPSIDE-DOWN BOWL] code to be put here
            sleep(2)

        print(f"{name.capitalize()} packed successfully!")

        # Return to home position before next product
        arm.home()
        sleep(2)

    print("\nAll products packed successfully!")
    arm.set_led_colour(LED_GREEN)  # Green light
    sleep(1)

def main():
    """
    Made by: Team (so everyone)
    Runs the warehouse ordering system.

    Process:
    1. Authenticate user (sign up or log in)
    2. Scan products
    3. Lookup product prices
    4. Pack products using the Q-Arm
    5. Complete the order (discount, tax, invoice)
    6. Show customer summary when done

    No parameters. No return values. Outputs the interface to the user (i.e. the output from the other functions).
    """

    print("Welcome to the warehouse system!")

    # Authenticate user (sign-up handled inside authenticate)
    userid = authenticate()

    continue_ordering = True
 
    while continue_ordering:
        # Get scanned products
        #scanned_products = scan_barcode()

        if not scanned_products:
            print("No products entered. Please try again.\n")
            continue

        # Lookup product details and prices
        product_list = lookup_products(scanned_products)

        # Pack products using Q-Arm
        pack_products(product_list)

        # Complete order (calculate totals, apply discount, update orders.csv)
        complete_order(userid, product_list)

        # Ask if user wants to process another order
        response = input("\nWould you like to process another order? (y/n): ").lower().strip()
        if response == "y":
            continue_ordering = True
        else:
            continue_ordering = False

    # Display customer order summary
    print("\nGenerating your customer summary...\n")
    customer_summary(userid)

main()