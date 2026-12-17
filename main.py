import json
import time
import os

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
    time.sleep(1)
    print("Louvre, Paris. \033[33m2:00 AM\033[0m when the director discovers that \033[31m4 major jewels\033[0m disappeared from the Apollo Galery...")


title()


def main() :
    title()
    username = input('Before we begin, what is your \033[35mname\033[0m ? :')


