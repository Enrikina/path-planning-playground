from typing import Protocol, Tuple
from python_algorithms.solver_output import SolverOutput
import numpy as np

class Solver(Protocol):

    def solve(self) -> SolverOutput:
        ...

    def re_init(self, start=Tuple[int, int], end=Tuple[int, int], grid=np.ndarray):
        ...