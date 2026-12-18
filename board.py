
from settings import ROWS, COLS


class Board:

    def __init__(self):
        self.grid = [
            [None for _ in range(COLS)]
            for _ in range(ROWS)
        ]

    def is_valid(self, piece):
        """Check whether a piece can occupy its current position."""

        for y, row in enumerate(piece.shape):
            for x, cell in enumerate(row):

                if not cell:
                    continue

                px = piece.x + x
                py = piece.y + y

                # Check board boundaries
                if px < 0 or px >= COLS or py >= ROWS:
                    return False

                # Check collision with locked blocks
                if py >= 0 and self.grid[py][px] is not None:
                    return False

        return True

    def lock_piece(self, piece):
        """Permanently place a piece on the board."""

        for y, row in enumerate(piece.shape):
            for x, cell in enumerate(row):

                if cell:
                    px = piece.x + x
                    py = piece.y + y

                    # Piece reached above the board
                    if py < 0:
                        return False

                    self.grid[py][px] = piece.color

        return True

    def clear_lines(self):
        """Remove completed rows and return the number cleared."""

        remaining = [
            row for row in self.grid
            if any(cell is None for cell in row)
        ]

        cleared = ROWS - len(remaining)

        # Add empty rows at the top
        for _ in range(cleared):
            remaining.insert(0, [None] * COLS)

        self.grid = remaining

        return cleared
