from python_algorithms.solver_output import SolverOutput
from typing import Tuple, List, Set, Optional
import numpy as np
from collections import deque

class PotentialFieldSolver:

    def __init__(self, start: Tuple[int, int] = (0,0), end: Tuple[int, int] = (0,0), grid: np.ndarray =np.zeros((1,1))) -> None:
        self.re_init(start=start, end=end, grid=grid)
                     
    def solve(self) -> SolverOutput:
        # Work was frontloaded in potential field definition, just follow the breadcrumbs.
        if self.path[-1] == self.end:
            return SolverOutput(new_frontier=[], finished=True, just_visited_path=self.path)

        succs = self.get_successors(self.path[-1], set())


        # No successors means you're trapped. Give up.
        if not succs:
            return SolverOutput(new_frontier= set(), finished=False, just_visited_path=self.start)

        best_succ: Optional[Tuple[int, Tuple[int, int]]] = None
        for succ in succs:
            succ_score = self.potential_grid[*succ]
            if best_succ is None or succ_score < best_succ[0]:
                best_succ = (succ_score, succ)

        self.path.append(best_succ[1])
        new_frontier = succs

        return SolverOutput(new_frontier=new_frontier, finished=False, just_visited_path=self.path)


    def get_successors(self, pos: Tuple[int, int], visited: Set[Tuple[int, int]]) -> List[Tuple[int, int]]:
        succs = []
        
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dir in dirs:
            new_row = pos[0] + dir[0]
            new_col = pos[1] + dir[1]

            if 0 <= new_row < self.grid_shape[0] and 0 <= new_col < self.grid_shape[1] and self.grid[new_row, new_col] != 1 and (new_row, new_col) not in visited:
                succs.append((new_row, new_col))

        return succs
    
    def make_potential_grid(self, grid: np.ndarray) -> np.ndarray:
        # Wavefront expansion is more expensive than A* for one run
        # but can be infinitely reapplied once done. 

        empty_potential = np.zeros_like(grid)

        visited = set()
        discovery = deque()
        discovery.append((0, self.end))

        while discovery:
            score, pos = discovery.popleft()

            if pos in visited:
                continue
            visited.add(pos)

            empty_potential[*pos] = score

            succs = self.get_successors(pos, visited)
            for succ in succs:
                discovery.append((score + 1, succ))

        return empty_potential

    def re_init(self, start=Tuple[int, int], end=Tuple[int, int], grid=np.ndarray):
        self.start = start
        self.end = end
        self.grid = grid
        self.grid_shape = np.shape(grid)

        self.potential_grid = self.make_potential_grid(self.grid)
        self.path = [self.start]

