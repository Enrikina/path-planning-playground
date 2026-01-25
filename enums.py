from enum import Enum


class State(Enum):
    MENU = 'menu'
    MAP = 'map'
    LOOP = 'loop'

class MapMode(Enum):
    DRAW = 'draw'
    ERASE = 'erase'