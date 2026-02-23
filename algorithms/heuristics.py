from typing import Any, Tuple
from algorithms import utils
from algorithms.problems import MultiSurvivorProblem
import math

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0


def manhattanHeuristic(state, problem):
    """
    Distancia Manhattan del robot al objetivo (SimpleSurvivorProblem).
    Funciona aunque el atributo del objetivo cambie (goal, goalState, etc.).
    """
    x1, y1 = state #ubicacion carro
    x2, y2 = problem.goal #ubicacion objeto

    resp = abs(x1 - x2) + abs(y1 - y2)

    return resp #devuelve un numero

    


def euclideanHeuristic(state, problem):
    """
    Distancia Euclidiana del robot al objetivo.
    Compatible con distintos nombres de atributo del goal.
    """
    x1, y1 = state #ubicacion carro
    x2, y2 = problem.goal #ubicacion objeto

    teoremaPitagorasSinRaiz = ((x1 - x2)**2) + ((y1 - y2)**2)
    resp = math.sqrt(teoremaPitagorasSinRaiz)

    return resp #devuelve un numero

    


def survivorHeuristic(state: Tuple[Tuple, Any], problem: MultiSurvivorProblem):
    """
    Your heuristic for the MultiSurvivorProblem.

    state: (position, survivors_grid)
    problem: MultiSurvivorProblem instance

    This must be admissible and preferably consistent.
    """
    posicion, matrixSobrevivientes = state
    x1, y1 = posicion

    sobrevivientes = []

    for x in range(matrixSobrevivientes.width):
        for y in range(matrixSobrevivientes.height):
            if matrixSobrevivientes[x][y]:
                sobrevivientes.append((x, y))

  
    if len(sobrevivientes) == 0:
        resp = 0
        return resp

    distanciaMinima = float("inf")
 
    for (x2, y2) in sobrevivientes:
        distancia = abs(x1 - x2) + abs(y1 - y2)

        if distancia < distanciaMinima:
            distanciaMinima = distancia

    resp = distanciaMinima
    return resp


man = manhattanHeuristic
eucl = euclideanHeuristic
sur = survivorHeuristic