#import sys

#sys.path.append("../")

from time import sleep
#from Common.qarm_interface_wrapper import *

GRIPPER_IMPLEMENTATION = 1
#arm = QArmInterface(GRIPPER_IMPLEMENTATION)
#scan_barcode = BarcodeScanner.scan_barcode

from authenticate import authenticate
from lookup_products import lookup_products
from pack_products import pack_products
from complete_order import complete_order
from customer_summary import customer_summary

def main():
    """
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
        scanned_products = "Sponge Bottle Rook"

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