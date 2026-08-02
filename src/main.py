from states import *
from hillClimbing import *
import os
def clearScreen():
    os.system("cls" if os.name == "nt" else "clear")

def printAnswer(state, cost, i):
    print(state)
    print("Cost: ", cost)
    print("Iterations:", i)

loop = True
while loop:
    clearScreen()
    print("What do you want to do?")
    print("1. Hill Climbing")
    print("2. Simulated Annealing")
    print("3. Genetic Algorithm")
    print("4. Exit")
    menu = int(input("> "))
    
    if menu == 1:
        clearScreen()
        print("Which Hill Climbing?")
        print("1. Steepest - Ascent")
        print("2. Sideways Move")
        print("3. Stochastic")
        print("4. Random Restart")
        menuHill = int(input("> "))
        if menuHill != 1 and menuHill != 2 and menuHill != 3 and menuHill != 4:
            print("ERROR: Please check again!")
            input()
            continue
        clearScreen()
        print("Which mode?")
        print("1. Distance")
        print("2. Time")
        menuMode = int(input("> "))
        if menuMode != 1 and menuMode != 2:
            print("ERROR: Please check again!")
            input()
            continue
        clearScreen()

        modes = {
            1: "distance",
            2: "time"
        }

        hillAlgorithms = {
            1: hillClimbing,
            2: sidewaysMoveHillClimbing,
            3: stochasticHillClimbing,
            4: randomRestartHillClimbing
        }

        mode = modes[menuMode]
        algorithm = hillAlgorithms[menuHill]

        state, cost, i = algorithm(mode)
        printAnswer(state, cost, i)
        input("Enter to clear result")

    elif menu == 2: #BELUM
        print("SA")

    elif menu == 3: #BELUM
        print("GA")

    elif menu == 4:
        loop = False
    
    else:
        print("ERROR: Please check again!")
        input()
