from states import *
from objectiveFunction import *

def hillClimbing(mode):
    currentState = generateRandomState()
    currentCost = calculateCost(currentState, mode)

    for i in range(100):
        bestNeighbor = None
        bestCost = float("inf")
        for j in range(50):
            neighbor = generateNeighborStateHC(currentState, mode)
            cost = calculateCost(neighbor, mode)

            if cost < bestCost:
                bestNeighbor = neighbor
                bestCost = cost

        if bestCost < currentCost:
            currentState = bestNeighbor
            currentCost = bestCost
        else:
            break

    return currentState, currentCost, i

def sidewaysMoveHillClimbing(mode):
    currentState = generateRandomState()
    currentCost = calculateCost(currentState, mode)
    noImprovement = 0

    for i in range(100):
        bestNeighbor = None
        bestCost = float("inf")
        for j in range(50):
            neighbor = generateNeighborStateHC(currentState, mode)
            cost = calculateCost(neighbor, mode)

            if cost < bestCost:
                bestNeighbor = neighbor
                bestCost = cost

        if bestCost < currentCost:
            currentState = bestNeighbor
            currentCost = bestCost
            noImprovement = 0
        elif bestCost == currentCost:
            currentState = bestNeighbor
            currentCost = bestCost
            noImprovement += 1           
        else:
            noImprovement+=1

        if noImprovement >= 5:
            break

    return currentState, currentCost, i

def stochasticHillClimbing(mode):
    currentState = generateRandomState()
    currentCost = calculateCost(currentState, mode)

    for i in range(100):
        improving = []
        for j in range(50):
            neighbor = generateNeighborStateHC(currentState, mode)
            cost = calculateCost(neighbor, mode)

            if cost < currentCost:
                improving.append((neighbor, cost))

        if not improving:
            break

        currentState, currentCost = random.choice(improving)

    return currentState, currentCost, i    
        
def randomRestartHillClimbing(mode):
    bestCost = float('inf')
    bestState = None
    besti = 0
    
    for i in range(100):
        currentState, currentCost, currenti = hillClimbing(mode)
        if currentCost < bestCost:
            bestCost = currentCost
            bestState = currentState
            besti = currenti

    return bestState, bestCost, besti