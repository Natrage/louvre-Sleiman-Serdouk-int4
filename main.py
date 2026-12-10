def title() :
    for i in range(25) :
        print("=",end="")
    print()
    print()
    for i in range(1, 5 + 1):
        print("  ", end="")
        print("  " * (5 - i), end="")
        for j in range(i):
            if j == 0:
                print("*", end="")
            else:
                print(" - *", end="")
        print(end="\n")
    print()
    for i in range(25):
        print("=", end="")
    print()
    print()
    print("  The Louvre Mystery")
    n = input("Press A to start or B to continue : ")
    print()

    if n == "a" or n == "A" :
        print()
        print("Paris, one night in March. Four major jewels disappear from the Apollo Gallery of the Louvre:")
        print("the Queen's Necklace")
        print("the Imperial Diadem")
        print("the Bourbon Brooch")
        print("the Empress's Bracelet.")
        print("A call from the museum gives you the mission of solving the case.")
        print("Your turn, Detective ! Enter your name to start the investigation :")

title()