import numpy as np
from typing import Tuple, List 
from dataclasses import dataclass
import heapq
from python_algorithms.solver_output import SolverOutput


@dataclass
class AStarNode:
    steps_taken: int
    path: List[Tuple[int, int]]

    def __lt__(self, other):
        return self.steps_taken <= other.steps_taken

class AStarSolver:
    def __init__(self, start: Tuple[int, int] = (0,0), end: Tuple[int, int] = (0,0), grid: np.ndarray =np.zeros((1,1))) -> None:
        self.re_init(start=start, end=end, grid=grid)

    def re_init(self, start: Tuple[int, int], end: Tuple[int, int], grid: np.ndarray) -> None:
        self.start = start
        self.end = end
        self.grid = grid
        self.grid_size = np.shape(self.grid)

        self.discovery = [(self.get_score(self.start), AStarNode(steps_taken=0, path=[self.start]))]
        heapq.heapify(self.discovery)

        self.visited = set()

    def get_score(self, node: Tuple[int, int], num_steps: int = 0) -> float: 
        # Lower numbers are better.
        distance_to_goal = abs(self.end[1] - node[1]) + abs(self.end[0] - node[0])
        return num_steps + distance_to_goal

    def get_successors(self, node: AStarNode) -> List[AStarNode]:
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        cur_pos = node.path[-1]

        succs = []

        for dir_row, dir_col in dirs:
            new_row = cur_pos[0] + dir_row
            new_col = cur_pos[1] + dir_col

            if not 0 <= new_row < self.grid_size[0] or not 0 <= new_col < self.grid_size[1] or self.grid[new_row, new_col] == 1:
                continue
            succs.append(AStarNode(steps_taken=node.steps_taken + 1, path=node.path + [(new_row, new_col)]))
        return succs

    def solve(self) -> SolverOutput:
        while self.discovery: 
            _, cur_node = heapq.heappop(self.discovery)
            cur_pos = cur_node.path[-1]

            if cur_pos in self.visited:
                continue
            
            self.visited.add(cur_pos)

            # Goal check
            if cur_pos == self.end:
                return SolverOutput(new_frontier=set(), finished=True, just_visited_path=cur_node.path)

            # Successor finding 
            new_succs = self.get_successors(cur_node)

            for succ in new_succs:
                heapq.heappush(self.discovery, (self.get_score(succ.path[-1], succ.steps_taken), succ))
            return SolverOutput(new_frontier=[node.path[-1] for node in new_succs], finished=False, just_visited_path=cur_node.path)
        

        # Fail state.
        return SolverOutput(new_frontier= set(), finished=False, just_visited_path=self.start)