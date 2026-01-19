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