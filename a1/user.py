from dataclasses import dataclass
import time
import os

@dataclass
class DataBase:
    userName: str
    userPassword: str
    isLocked: bool

print("Welcome to the Lock System!\nPlease enter your username and password to login the system.")

DataBase.userName = str(input("Enter Username:"))
DataBase.userPassword = str(input("Enter Password:"))

attempts = int(0)
 
while attempts in range (int(3)):
    os.system('clear')
    print("Remaining Attempts: ", 3 - attempts)
    enteredUser = str(input("Please Enter Username: "))
    enteredPass = str(input("Please Enter Password: "))
    if enteredPass != DataBase.userPassword:
        if(enteredUser != DataBase.userName):
            print("Such User Does Not Exist.")
            attempts += 1
        else:
            print("Wrong User Name, or Password")
            attempts += 1
    else:
        if(enteredPass == DataBase.userPassword):
            if(enteredUser == DataBase.userName):
                print("LOGGING INTO ACCOUNT...")
                exit()
            elif(enteredUser == DataBase.userName):
                print("Wrong User Name, or Password")
                attempts += 1
    time.stop(1.5)


if(attempts == 2):
    print("LOGIN ATTEMPT FAILED: ACCOUNT IS NOW LOCKED")
    DataBase.isLocked = True