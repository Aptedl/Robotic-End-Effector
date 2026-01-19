import bcrypt
import csv
import os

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
            print("Please re-enter your password so it fits the requirements.")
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

if __name__ == "__main__":
    sign_up()