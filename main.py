from main_game import MainGame
from python_algorithms.a_star_solver import AStarSolver


def main():
    solver = AStarSolver()

    #TODO: Start game up here. 
    MainGame(solver=solver)

    #TODO: Take args on cpp vs python? 
    ...

if __name__ == "__main__":
    main()