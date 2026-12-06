from enum import Enum

class MovementEnum(Enum):
    LEFT = "L"
    RIGHT = "R"


def create(direction):
    return MovementEnum(direction)