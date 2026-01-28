from typing import Tuple, List 
from dataclasses import dataclass

@dataclass
class SolverOutput:
    new_frontier: List[Tuple[int, int]]
    finished: bool 
    just_visited_path: List[Tuple[int, int]]