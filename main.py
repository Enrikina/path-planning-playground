import sys
import os

# Add build directory to path
build_path = os.path.join(os.path.dirname(__file__), 'cpp_algorithms/build')
sys.path.append(build_path)

from main_game import MainGame
from python_algorithms.a_star_solver import AStarSolver
from python_algorithms.potential_field_solver import PotentialFieldSolver
try:
    from path_planning_cpp import AStarSolver as CppAStarSolver
except ImportError:
    print(f"Could not import path_planning_cpp from {build_path}. ensure it is built.")
    sys.exit(1)


def main():
    solver = CppAStarSolver()

    #TODO: Start game up here. 
    MainGame(solver=solver)

    #TODO: Take args on cpp vs python? 
    ...

if __name__ == "__main__":
    main()