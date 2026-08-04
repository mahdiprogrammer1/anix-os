import os
import random
from getpass import getpass
import pickle
from colorama import *
import time
import sys
from datetime import datetime
import keyboard

username = input("Username : ")
password = getpass("Password : ")
pickle.dump(username, open("username.pkl", "wb"))
pickle.dump(password, open("password.pkl", "wb"))

while True:
    user_input = input("$ ")

    
    if user_input == "rps":
        print("Loading....")
        time.sleep(5)
        while True:
            if os.name == 'nt':
                os.system("cls")
            else:
                os.system("clear")
            print("""
            ██████╗░██████╗░░██████╗
            ██╔══██╗██╔══██╗██╔════╝
            ██████╔╝██████╔╝╚█████╗░
            ██╔══██╗██╔═══╝░░╚═══██╗
            ██║░░██║██║░░░░░██████╔╝
            ╚═╝░░╚═╝╚═╝░░░░░╚═════╝░
            """)
            startmenu = input("Start Game / Exit ? ".lower())
            
            if startmenu == 'start game' or startmenu == 'start':
                if os.name == 'nt':
                    os.system("cls")
                else:
                    os.system("clear")
                print("Loading")
                time.sleep(5)
                if os.name == 'nt':
                    os.system("cls")
                else:
                    os.system("clear")
                player_win = 0
                computer_win = 0
                options_game = ['r', 'p', 's']
                while True:
                    player = input("R / P / S or q to Exit: ".lower())
                    if (player == 'q'):
                        if os.name == 'nt':
                            os.system("cls")
                        else:
                            os.system("clear")
                        print("Exiting...")
                        print("Player Win : ", player_win)
                        print("Computer Win : ", computer_win)
                        time.sleep(5)
                        break
                    elif (player not in options_game):
                        continue
                    random_no = random.randint(0, 2)
                    computer = options_game[random_no]
                    if (player == 's' and computer == 'p'):
                        print("Player Win....")
                        player_win += 1
                    elif (player == 'p' and computer == 'r'):
                        print("Player Win....")
                        player_win += 1
                    elif (player == 'r' and computer == 's'):
                        print("Player Win....")
                        player_win += 1
                    elif (computer == 's' and player == 'p'):
                        print("Computer Win....")
                        computer_win += 1
                    elif (computer == 'p' and player == 'r'):
                        print("Computer Win....")
                        computer_win += 1
                    elif (computer == 'r' and player == 's'):
                        print("Computer Win....")
                        computer_win += 1
                    elif (computer == player):
                        print("Equal")
                    else:
                        print("it Was Worng")
                else:
                    print("Error")
            elif startmenu == 'exit' or startmenu == 'quit':
                if os.name == 'nt':
                    os.system("cls")
                else:
                    os.system("clear")
                print("Bye Bye....")
                time.sleep(5)
                print(Fore.RESET)
                break
    elif user_input == "calculator":
        num1 = float(input("Number 1 : "))
        num2 = float(input("Number 2 : "))
        operation = input("Operation : ")

        if operation == "+":
            print(f"{num1 + num2}")
        elif operation == "-":
            print(f"{num1 - num2}")
        elif operation == "*":
            print(f"{num1 * num2}")
        elif operation == "/":
            print(f"{num1 / num2}")
        else:
            print("Operation Is Not Vaild")
    elif user_input == "time":
        print(f"{datetime.hour}:{datetime.minute}:{datetime.second}")
    elif user_input == "cls" or user_input == "clear":
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
    elif user_input == "anixpad-writer":
        text_writer = input("")
        pickle.dump(text_writer, open("text.pkl", "wb")) 
    elif user_input == "anixpad-reader":
        loaded = pickle.load(open("text.pkl", "rb"))
        print(loaded)
    elif user_input == "anixpad-clear":
        if os.name == "nt":
            os.system("del text.pkl")
        else:
            os.system("rm text.pkl")
    elif user_input == "personalize":
        color_change = input("Select To Color : ")
        if color_change == "red":
            print(Fore.RED)
        elif color_change == "green":
            print(Fore.GREEN)
        elif color_change == "blue":
            print(Fore.BLUE)
        elif color_change == "cyan":
            print(Fore.CYAN)
        elif color_change == "yellow":
            print(Fore.YELLOW)
        elif color_change == "reset":
            print(Fore.RESET)
        else:
            print("Color Is Not Vaild")
    elif user_input == "whoami":
        print(username)
    elif user_input == "shutdown":
        print("Logging OFF....")
        time.sleep(3)
        print("Shuting down....")
        if os.name == "nt":
            os.system("del password.pkl username.pkl")
        else:
            os.system("rm username.pkl password.pkl")
        time.sleep(3)
        sys.exit()
    elif user_input == "about":
        print("""

───────────────────────────────────────────────────────────────────────────────────────────────────
─██████████████─██████──────────██████─██████████─████████──████████─██████████████─██████████████─
─██░░░░░░░░░░██─██░░██████████──██░░██─██░░░░░░██─██░░░░██──██░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
─██░░██████░░██─██░░░░░░░░░░██──██░░██─████░░████─████░░██──██░░████─██░░██████░░██─██░░██████████─
─██░░██──██░░██─██░░██████░░██──██░░██───██░░██─────██░░░░██░░░░██───██░░██──██░░██─██░░██─────────
─██░░██████░░██─██░░██──██░░██──██░░██───██░░██─────████░░░░░░████───██░░██──██░░██─██░░██████████─
─██░░░░░░░░░░██─██░░██──██░░██──██░░██───██░░██───────██░░░░░░██─────██░░██──██░░██─██░░░░░░░░░░██─
─██░░██████░░██─██░░██──██░░██──██░░██───██░░██─────████░░░░░░████───██░░██──██░░██─██████████░░██─
─██░░██──██░░██─██░░██──██░░██████░░██───██░░██─────██░░░░██░░░░██───██░░██──██░░██─────────██░░██─
─██░░██──██░░██─██░░██──██░░░░░░░░░░██─████░░████─████░░██──██░░████─██░░██████░░██─██████████░░██─
─██░░██──██░░██─██░░██──██████████░░██─██░░░░░░██─██░░░░██──██░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
─██████──██████─██████──────────██████─██████████─████████──████████─██████████████─██████████████─
───────────────────────────────────────────────────────────────────────────────────────────────────
version 0.1
beta
""")
    elif user_input == "":
        pass
    elif user_input == "help":
        print("""
    1. rps (Start to RPS Game)
    2. calculator (Start to Calculator)
    3. time (Check The Time)
    4. cls or clear (Clear the Terminal)
    5. anixpad-writer (Writing Text)
    6. anixpad-reader (Reading Text)
    7. anixpad-clear (Clear the Text)
    8. personalize (Customize the OS)
    9. whoami (Check the UserName)
    10. shutdown (Shutdown The Os)
    11. about (About OS)
    """)
    else:
        print(f"{user_input}: Command Not Found")