import random
import sys


def getBestTask(tasks, candidates):
    bestTaskTime = sys.maxsize
    for c in candidates:
        time = tasks[c]
        if time < bestTaskTime:
            bestTaskTime = time
            bestTask = c
    return bestTask



def greedyWaitingTime(tasks):
    candidates = set()
    n = len(tasks)
    for i in range(n):
        candidates.add(i)
    sol = []
    while candidates: # and not esSol(): esta parte es relevante cuando la solución no cotiene todos los candidatos
        bestTask = getBestTask(tasks, candidates)
        sol.append(bestTask)
        candidates.remove(bestTask)
    return sol





#Waiting time
n = 10 #num elementos
tasks = [] #tareas a procesar
for i in range(n):
    tasks.append(random.uniform(44, 140))
print(tasks)
sol = greedyWaitingTime(tasks)
print(sol)