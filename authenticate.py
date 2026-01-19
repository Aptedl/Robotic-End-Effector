from sign_up import sign_up
import bcrypt
import csv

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
                

                ### OLD CODE FROM BEFORE sign_up() WAS CHANGED:
                # # Read users.csv and populate list with user info
                # file = open('users.csv', 'r')
                # user_file = file.readlines()
                # for user in range(len(user_file)):
                #     user_file[user] = user_file[user][:].split(',')

                # # Check if login info belongs to existing user
                # for user in user_file:
                #     if userid == user[0] and bcrypt.checkpw(password.encode('utf-8'), user[1].encode('utf-8')):
                #         login = True

                # if login == True:
                #     print('Login Successful!')
                #     return userid # Return userid if login successful
                # else:
                #     print('The information you entered does not match any existing user...')