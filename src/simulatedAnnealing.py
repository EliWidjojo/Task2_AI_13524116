from states import *
from objectiveFunction import *
import math
import random

def simulatedAnnealing(mode):
    t = 50
    cooling = 0.999

    currentState = generateRandomState()
    currentCost = calculateCost(currentState, mode)

    bestState = deepCopyState(currentState)
    bestCost = currentCost

    for i in range(5000):
        neighbor = generateNeighborStateSA(currentState, mode)
        neighborCost = calculateCost(neighbor, mode)
        deltaE = neighborCost - currentCost

        if deltaE < 0:
            currentState = neighbor
            currentCost = neighborCost

        else: #deltaE >= 0
            probability = math.exp(-deltaE/t)

            if random.random() < probability:
                currentState = neighbor
                currentCost = neighborCost   

        if currentCost < bestCost:
            bestState = deepCopyState(currentState)
            bestCost = currentCost

        t = t*cooling

        if t < 0.01:
            break

    return bestState, bestCost, i           