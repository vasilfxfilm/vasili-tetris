
import random
from settings import COLS, COLORS


SHAPES = [
    # I
    [[1, 1, 1, 1]],

    # J
    [[1, 0, 0],
     [1, 1, 1]],

    # L
    [[0, 0, 1],
     [1, 1, 1]],

    # O
    [[1, 1],
     [1, 1]],

    # S
    [[0, 1, 1],
     [1, 1, 0]],

    # T
    [[0, 1, 0],
     [1, 1, 1]],

    # Z
    [[1, 1, 0],
     [0, 1, 1]],

    # amogus
    [[0, 1, 1, 0],
     [1, 0, 1, 1],
     [1, 1, 1, 1],
     [1, 1, 1, 1],
     [1, 0, 1, 0]]
]


class Piece:

    def __init__(self):
        self.shape_id = random.randrange(len(SHAPES))

        # Copy the shape so rotations don't modify the original
        self.shape = [row[:] for row in SHAPES[self.shape_id]]

        self.color = COLORS[self.shape_id]

        # Starting position
        self.x = COLS // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        """Rotate the piece 90 degrees clockwise."""

        self.shape = [
            list(row) for row in zip(*self.shape[::-1])
        ]
