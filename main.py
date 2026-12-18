
import pygame
import sys

from settings import *
from pieces import Piece
from board import Board


pygame.init()

# Initialize window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24, bold=True)
small_font = pygame.font.SysFont("Arial", 16)


def draw_block(x, y, color, size=CELL_SIZE):
    """Draw an individual Tetris block."""

    rect = pygame.Rect(x, y, size, size)

    pygame.draw.rect(screen, color, rect.inflate(-2, -2))
    pygame.draw.rect(screen, WHITE, rect.inflate(-2, -2), 1)


def draw_piece(piece):
    """Draw the currently falling piece."""

    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):

            if cell:
                draw_block(
                    (piece.x + x) * CELL_SIZE,
                    (piece.y + y) * CELL_SIZE,
                    piece.color
                )


def draw_board(board):
    """Draw the game board and all locked blocks."""

    pygame.draw.rect(
        screen,
        GRAY,
        (0, 0, BOARD_WIDTH, BOARD_HEIGHT)
    )

    for y in range(ROWS):
        for x in range(COLS):

            color = board.grid[y][x]

            if color is not None:
                draw_block(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    color
                )

            # Grid lines
            pygame.draw.rect(
                screen,
                BLACK,
                (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                1
            )


def draw_next(piece):
    """Display the next piece in the sidebar."""

    draw_text("NEXT", BOARD_WIDTH + 25, 40)

    size = 22
    shape = piece.shape

    shape_width = len(shape[0]) * size
    start_x = BOARD_WIDTH + (SIDEBAR_WIDTH - shape_width) // 2

    for y, row in enumerate(shape):
        for x, cell in enumerate(row):

            if cell:
                draw_block(
                    start_x + x * size,
                    90 + y * size,
                    piece.color,
                    size
                )


def draw_text(text, x, y, font_type=font):
    """Draw text on the screen."""

    image = font_type.render(str(text), True, WHITE)
    screen.blit(image, (x, y))


def finish_piece(board, piece):
    """Lock a piece and clear completed lines."""

    if not board.lock_piece(piece):
        return -1

    return board.clear_lines()


def reset_game():
    """Create a fresh game."""

    board = Board()
    current = Piece()
    next_piece = Piece()

    score = 0
    lines = 0
    level = 1

    return board, current, next_piece, score, lines, level


def main():

    board, current, next_piece, score, lines, level = reset_game()

    game_over = False

    fall_timer = 0
    fall_speed = START_FALL_SPEED

    running = True

    while running:

        dt = clock.tick(FPS)
        fall_timer += dt

        # Handle events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if game_over:

                    if event.key == pygame.K_r:
                        board, current, next_piece, score, lines, level = reset_game()

                        game_over = False
                        fall_timer = 0
                        fall_speed = START_FALL_SPEED

                    continue

                # Move left
                if event.key == pygame.K_LEFT:
                    current.x -= 1

                    if not board.is_valid(current):
                        current.x += 1

                # Move right
                elif event.key == pygame.K_RIGHT:
                    current.x += 1

                    if not board.is_valid(current):
                        current.x -= 1

                # Rotate
                elif event.key == pygame.K_UP:

                    old_shape = current.shape
                    current.rotate()

                    if not board.is_valid(current):
                        current.shape = old_shape

                # Soft drop
                elif event.key == pygame.K_DOWN:
                    current.y += 1

                    if not board.is_valid(current):
                        current.y -= 1

                # Hard drop
                elif event.key == pygame.K_SPACE:

                    while True:
                        current.y += 1

                        if not board.is_valid(current):
                            current.y -= 1
                            break

                    cleared = finish_piece(board, current)

                    if cleared == -1:
                        game_over = True

                    else:
                        score += [0, 100, 300, 500, 800][cleared] * level
                        lines += cleared

                        level = lines // 10 + 1
                        fall_speed = max(
                            80,
                            START_FALL_SPEED - (level - 1) * 40
                        )

                        current = next_piece
                        next_piece = Piece()

                        if not board.is_valid(current):
                            game_over = True

                    fall_timer = 0

        # Automatic falling
        if not game_over and fall_timer >= fall_speed:

            fall_timer = 0
            current.y += 1

            if not board.is_valid(current):

                current.y -= 1

                cleared = finish_piece(board, current)

                if cleared == -1:
                    game_over = True

                else:
                    score += [0, 100, 300, 500, 800][cleared] * level
                    lines += cleared

                    level = lines // 10 + 1
                    fall_speed = max(
                        80,
                        START_FALL_SPEED - (level - 1) * 40
                    )

                    current = next_piece
                    next_piece = Piece()

                    if not board.is_valid(current):
                        game_over = True

        # Draw everything
        screen.fill(BLACK)

        draw_board(board)

        if not game_over:
            draw_piece(current)

        # Sidebar
        pygame.draw.rect(
            screen,
            BLACK,
            (BOARD_WIDTH, 0, SIDEBAR_WIDTH, WINDOW_HEIGHT)
        )

        draw_next(next_piece)

        draw_text("SCORE", BOARD_WIDTH + 25, 190)
        draw_text(score, BOARD_WIDTH + 25, 225)

        draw_text("LEVEL", BOARD_WIDTH + 25, 290)
        draw_text(level, BOARD_WIDTH + 25, 325)

        draw_text("LINES", BOARD_WIDTH + 25, 390)
        draw_text(lines, BOARD_WIDTH + 25, 425)

        draw_text("CONTROLS", BOARD_WIDTH + 20, 510, small_font)
        draw_text("LEFT / RIGHT: Move", BOARD_WIDTH + 20, 540, small_font)
        draw_text("UP: Rotate", BOARD_WIDTH + 20, 565, small_font)
        draw_text("DOWN: Soft drop", BOARD_WIDTH + 20, 590, small_font)
        draw_text("SPACE: Hard drop", BOARD_WIDTH + 20, 615, small_font)

        # Game over overlay
        if game_over:

            overlay = pygame.Surface((BOARD_WIDTH, BOARD_HEIGHT))
            overlay.set_alpha(190)
            overlay.fill(BLACK)

            screen.blit(overlay, (0, 0))

            title = font.render("GAME OVER", True, WHITE)
            restart = small_font.render("Press R to restart", True, WHITE)

            screen.blit(
                title,
                (
                    BOARD_WIDTH // 2 - title.get_width() // 2,
                    BOARD_HEIGHT // 2 - 35
                )
            )

            screen.blit(
                restart,
                (
                    BOARD_WIDTH // 2 - restart.get_width() // 2,
                    BOARD_HEIGHT // 2 + 10
                )
            )

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
