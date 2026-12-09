#Name: Malaki Merrick
#Date: 9/24/2026
# Program Name:Decisions Assistant
# Description: This program will help the user choose what kind of food they want to eat
#License: MIT
#Version: 1.0


# This is the string needed to help make the decsision
print("=== Decisions Assistant===")
print("Welcome to the Decisions Assistant!")

Mexican = input("Do you want Mexican Food (yes/no): ").strip().lower()
if Mexican == "yes":
        print ("Good Choice!")
else:
    Italian =   input("Do you want Italian Food (yes/no): ").strip().lower()
    if Italian == "yes":
         print ("Good Choice")
    else:
        Chinese =  input("Do you want Chinese Food (yes/no): ").strip().lower()
        if Chinese == "yes":
         print ("Good Choice")
        else:
            Thai =  input("Do you want Thai Food (yes/no): ").strip().lower()
            if Thai == "yes":
                print ("Good Choice")
            else:
                Pizza =  input("Do you want Pizza (yes/no): ").strip().lower()
                if Pizza == "yes":
                    print ("Good Choice")
                else:
                    print ("I am out of recommendations")
