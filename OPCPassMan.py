"""
Author: OPCYBER23
Date: June 5, 2025
Version: 1.0
Description: Password management program that stores/displays user details
with passwords encrypted
"""

# Note: Sleep and \n often added to space things out and prevent
#  too much information coming up on screen at once,
#  so user can clearly understand what's happening at each step.

# Note: getpass only works in command line interface or the Terminal function of PyCharm
#



# Imported modules

import time

import getpass

import os

filename = "passwords.txt" # Global variable


def add_new_password():  # Self-created function
    url = input("Please enter the URL: ")
    username = input("Please enter your username: ")
    password = getpass.getpass("Please enter your password (this will not be visible on screen): ")
    # Note: getpass does not work in PyCharm - that whole line will be invisible
    # -- getpass only works in command line interface
    print("\n Your Password is now stored and encrypted!")
    print("\n" * 2)
    time.sleep(1)

    # ROT3 encryption
    charSet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz`~!@#$%^&*()_-=|\\}]{[\"':;?/>.<, "
    encPassword = "".join([charSet[(charSet.find(c) + 3) % 94] for c in password])

    entry = f"{url} || {username} || {encPassword} \n"

    # Check if the storage file already exists

    if not os.path.exists(filename):
        with open(filename, "w") as file:
            file.write("URL || USERNAME || PASSWORD" + "\n")

            # Write the heading into storage file

    with open("passwords.txt", "a") as file:
        file.write(entry)


# --------------
# Main program
# --------------


while True:




    # Welcome message/Program introduction

    print("\n")
    print("Welcome to Password Manager! \n -------------------------- \n")


    # Menu

    print("Please select from the following options: ")
    print("1. Add new password")
    print("2. View stored passwords")
    print("3. Exit the program")

    try:
        choice = int(input("Type the number for your selection and press Enter: "))
        # Local variable
    except ValueError:
        print("\nInvalid input! Please enter a number (1, 2, or 3).\n")
        time.sleep(.5)
        continue  # Sends back to menu options


    # Option 1: Enter new password

    if choice == 1:

        #Password entry

        add_new_password()   # Call self-created function




    # Option 2: View stored passwords

    elif choice == 2:
        print("\nStored Passwords:\n-------------------")
        print("URL || USERNAME || PASSWORD")
        print("\n")

        charSet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz`~!@#$%^&*()_-=|\\}]{[\"':;?/>.<, "

        if os.path.exists(filename):
            with open(filename, "r") as file:
                lines = file.readlines()

                # Skip the first line (header) for decryption

                for line in lines[1:]:
                    try:
                        url, username, encPassword = line.strip().split(" || ")

                        # Decrypt password

                        decPassword = "".join([charSet[(charSet.find(c) - 3) % 94] for c in encPassword])
                        print(f"{url} || {username} || {decPassword}")
                    except ValueError:
                        print("Malformed line or missing data.")
        else:
            print("No stored passwords found.")

        print("\n" * 2)
        time.sleep(1)

    # Option 3: Exit program

    elif choice == 3:
        print("Password Manager will now close... Goodbye. \n")
        time.sleep(.5)
        exit(0)

    # Or if any other number/character entered:

    else:
        print("\n Invalid selection. Please choose 1, 2, or 3.")
        time.sleep(.5)