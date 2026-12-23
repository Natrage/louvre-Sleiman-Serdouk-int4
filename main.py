import time
import savegame
import game
import utils

def title() :
    for i in range(30) :
        print("=",end="")
    print()
    print()
    for i in range(1, 6 + 1):
        print("  ", end="")
        print("  " * (6 - i), end="")
        for j in range(i):
            if j == 0:
                print("\033[38;5;208m*\033[0m", end="")
            else:
                print("\033[38;5;208m - *\033[0m", end="")
        print(end="\n")
    print()
    for i in range(30):
        print("=", end="")
    print()
    print()
    print("   \033[38;5;208mThe Louvre Mystery\033[0m")
    print()
    time.sleep(3)
    print("Louvre, Paris. \033[33m2:00 AM\033[0m when the director discovers that \033[31m4 major jewels\033[0m disappeared from the \033[34mApollo Galery\033[0m...")

def main() :
    title()
    time.sleep(2)
    username = input('Before we begin, what is your \033[35mname\033[0m ? :')
    while username == '' :
        username = input()
    print("Saving.",end="")
    detective = {
        "name" : username,
        "chapter" : 1,
        "score" : 0,
        "identified_suspects" : [],
        "found_clues" : []
    }
    time.sleep(1)
    print(".",end="")
    time.sleep(1)
    print(".",end="\n")
    time.sleep(1)
    print("\033[32mSaved !\033[0m")
    print()
    print()
    time.sleep(1)
    print("Dring, ", end="")
    time.sleep(1)
    print("Dring !", end="\n")
    time.sleep(1)
    print(".",end="")
    time.sleep(0.7)
    print(".", end="")
    time.sleep(0.7)
    print(".", end="")
    time.sleep(1)
    print("« Hello, detective",detective['name'],"?")
    time.sleep(1)
    print("Yes it's the director of the Louvre on the phone, I am calling you for a serious problem")
    time.sleep(2)
    print("Well.. How to explain... I may think some \033[33mjewels\033[0m from the \033[34mAppolo Galery\033[0m got stolen...")
    time.sleep(2)
    print("Will you come and investigate to find the culprit and the \033[33mjewels\033[0m ? »")
    time.sleep(4)
    game.press_enter()
    game.start_investigation(detective)

main()



