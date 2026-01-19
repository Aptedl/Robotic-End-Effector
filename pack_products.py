def pack_products(product_list):
    """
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
        #arm.set_led_colour(LED_BLUE)  # Blue = working
        #sleep(1)

        # Lowercase for easier matching
        name = name.lower().strip()

        if name == "sponge":
            print(" Moving to sponge location...")

            # arm.home()
            # sleep(2)
            # arm.rotate_gripper(-60)
            # sleep(2)
            # arm.rotate_gripper(12)
            # sleep(2)
            # arm.rotate_base(15)
            # sleep(2)
            # arm.rotate_shoulder(45)
            # sleep(2)
            # arm.rotate_elbow(-13)
            # sleep(2)
            # arm.rotate_gripper(-10000)
            # sleep(2)
            # arm.rotate_shoulder(-40)
            # sleep(2)

            # # Drop Zone
            # arm.home()
            # sleep(2)
            # arm.rotate_base(-50)
            # sleep(2)
            # arm.rotate_gripper(5)
            # sleep(2)

        elif name == "bottle":
            print(" Moving to bottle location...")

            # arm.rotate_gripper(-50)
            # sleep(2)
            # arm.rotate_gripper(10)
            # sleep(2)
            # arm.set_arm_position([0.6, 0.085, 0.1])
            # sleep(2)
            # arm.rotate_gripper(-2000)
            # sleep(2)
            # arm.rotate_shoulder(-40)
            # sleep(2)

            # # Drop Zone
            # arm.home()
            # sleep(2)
            # arm.rotate_base(-50)
            # sleep(2)
            # arm.rotate_gripper(5)
            # sleep(2)

        elif name == "rook":
            print(" Moving to rook location...")

            # arm.rotate_gripper(-50)
            # sleep(2)
            # arm.rotate_gripper(10)
            # sleep(2)
            # arm.set_arm_position([0.6, 0.02, 0.07])
            # sleep(2)
            # arm.rotate_gripper(-100000)
            # sleep(2)
            # arm.rotate_shoulder(-40)
            # sleep(2)

            # ## Drop Zone
            # arm.home()
            # sleep(2)
            # arm.rotate_base(-50)
            # sleep(2)
            # arm.rotate_gripper(5)
            # sleep(2)

        elif name == "d12":
            print(" Moving to die location...")

            # arm.rotate_gripper(-50)
            # sleep(2)
            # arm.rotate_gripper(10)
            # sleep(2)
            # arm.rotate_wrist(18)
            # sleep(1)
            # arm.set_arm_position([0.607, -0.062, 0.059])
            # sleep(2)
            # arm.rotate_gripper(-2000)
            # sleep(2)
            # arm.rotate_shoulder(-40)
            # sleep(2)

            # ## Drop Zone
            # arm.home()
            # sleep(2)
            # arm.rotate_base(-50)
            # sleep(2)
            # arm.rotate_gripper(5)
            # sleep(2)

        elif name == "witchhat":
            print(" Moving to witchhat location...")

            # arm.rotate_gripper(-50)
            # sleep(2)
            # arm.rotate_gripper(10)
            # sleep(2)
            # arm.rotate_wrist(13)
            # sleep(1)
            # arm.set_arm_position([0.607, -0.087, 0.061])
            # sleep(2)
            # arm.rotate_gripper(-2000)
            # sleep(2)
            # arm.rotate_shoulder(-40)
            # sleep(2)

            # ## Drop Zone
            # arm.home()
            # sleep(2)
            # arm.rotate_base(-50)
            # sleep(2)
            # arm.rotate_gripper(5)
            # sleep(2)

        elif name == "bowl":
            print(" Moving to bowl location...")

            # [UPSIDE-DOWN BOWL] code to be put here
            #sleep(2)

        print(f"{name.capitalize()} packed successfully!")

        # Return to home position before next product
        #arm.home()
        #sleep(2)

    print("\nAll products packed successfully!")
    #arm.set_led_colour(LED_GREEN)  # Green light
    #sleep(1)