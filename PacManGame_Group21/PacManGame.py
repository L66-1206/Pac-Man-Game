import os
import tkinter as tk
import pygame
import sys
from gui.screen import Screen
from game_logic.pacman import PacMan
from game_logic.maze import Maze
from game_logic.ghost import Ghost
from game_logic.dot import Dot
from game_logic.collisionhandler import CollisionHandler
from game_logic.fruit import Fruit
from gui.GameOver import GameButtons
from gui.init import Start

"""Haotian Liu"""
def initialize_game(SCREEN_WIDTH, SCREEN_HEIGHT, GUI_HEIGHT, maze_matrix, ghost_images, fruit_images):
    """Initializes the core components of the game and returns them"""
    MATRIX_COLS, MATRIX_ROWS = 25, 29
    cell_width = round(SCREEN_WIDTH / MATRIX_COLS)
    cell_height = round((SCREEN_HEIGHT - GUI_HEIGHT) / MATRIX_ROWS)

    screen = Screen(SCREEN_WIDTH, SCREEN_HEIGHT, "Pac-Man Game", "maze_new.jpg")
    maze = Maze(maze_matrix, cell_width, cell_height)
    pacman = PacMan(12 * cell_width, 14 * cell_height, "pacman.png", cell_width, cell_height)
    
    # Ghosts Initialization
    ghosts = []
    for img in ghost_images:
        ghost = Ghost(img, maze_matrix, cell_width, cell_height, ghosts, (14, 12))
        ghosts.append(ghost)
    
    excluded_positions = [(14, 12)] + [(g.row, g.col) for g in ghosts]
    dots = Dot(maze_matrix, cell_width, cell_height, excluded_positions)
    fruits = Fruit(maze_matrix, cell_width, cell_height, excluded_positions, fruit_images)

    return screen, maze, pacman, ghosts, dots, fruits, cell_width, cell_height

"""Haotian Liu, Yuanmeng Zhao, Liangyu An"""
def handle_input_events(event, current_direction, pacman, maze, GUI_HEIGHT, game_over, game_buttons):
    """Process the input event and return the updated direction"""
    if event.type == pygame.QUIT:
        return False, current_direction

    if game_over:
        action = game_buttons.handle_click(event, game_over)
        if action == 'exit':
            return False, current_direction
        elif action == 'retry':
            return 'restart', None

    if not game_over:
        if event.type == pygame.KEYDOWN and event.key in [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]:
            current_direction = event.key
        elif event.type == pygame.KEYUP and event.key == current_direction:
            current_direction = None

    return True, current_direction

"""Haotian Liu, Yuanmeng Zhao, Liangyu An"""
def update_game_logic(pacman, ghosts, dots, fruits, CollisionHandler, gameover_collision_sound, countdown_limit, start_time, current_time, fruits_generated):
    """Updated game logic, including timing and collision detection"""
    elapsed_time = current_time - start_time
    remaining_time = max(0, countdown_limit - int(elapsed_time))

    if remaining_time == 0 or (not dots.dot_positions and not fruits.fruit_data):
        pygame.mixer.Sound.play(gameover_collision_sound)
        return remaining_time, True, fruits_generated

    CollisionHandler.handle_pacman_dot_collision(pacman, dots)
    CollisionHandler.handle_pacman_fruit_collision(pacman, fruits)

    if not fruits_generated and elapsed_time > 10:
        fruits.generate_fruits(dots)
        fruits_generated = True

    for ghost in ghosts:
        if pacman.row == ghost.row and pacman.col == ghost.col:
            pygame.mixer.Sound.play(gameover_collision_sound)
            return remaining_time, True, fruits_generated

    return remaining_time, False, fruits_generated

"""Haotian Liu, Yuanmeng Zhao, Liangyu An"""
def draw_game_elements(screen, maze, dots, fruits, ghosts, pacman, game_buttons, GUI_HEIGHT, CollisionHandler, remaining_time, game_over):
    """Draw all game elements"""
    screen.draw_background(y_offset=50)
    maze.draw(screen.surface, GUI_HEIGHT)
    dots.draw(screen.surface, GUI_HEIGHT)
    fruits.draw(screen.surface, GUI_HEIGHT)
    for ghost in ghosts:
        ghost.draw(screen.surface, GUI_HEIGHT)
    pacman.draw(screen.surface, GUI_HEIGHT)

    pygame.draw.rect(screen.surface, (0, 0, 0), (0, 0, screen.width, GUI_HEIGHT))
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {CollisionHandler.score}", True, (255, 255, 255))
    timer_text = font.render(f"Time Left: {remaining_time}s", True, (225, 255, 255))
    screen.surface.blit(score_text, (400, 10))
    screen.surface.blit(timer_text, (10, 10))

    if game_over:
        game_buttons.draw()
        final_score_text = font.render(f"Final Score: {CollisionHandler.score}", True, (0, 0, 0), (255, 255, 255))
        screen.surface.blit(final_score_text, (200, 250))

    pygame.display.flip()

"""Haotian Liu, Yuanmeng Zhao, Liangyu An"""
def saber():
    pygame.init()
    pygame.mixer.init()

    gameover_collision_sound = pygame.mixer.Sound("music/gameover.mp3")
    pygame.mixer.music.load("music/backgruond-sunset-beach.mp3")
    pygame.mixer.music.play(-1, 0.0)

    SCREEN_WIDTH, SCREEN_HEIGHT, GUI_HEIGHT = 575, 717, 50
    countdown_limit = 120
    maze_matrix = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
        [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
        [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
        [1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1],
        [1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]
    ghost_images = ["ghost_b.png", "ghost_p.png", "ghost_r.png"]
    fruit_images = ["apple.png", "cherry.png", "orange.png", "strawberry.png"]

    """Haotian Liu, Yuanmeng Zhao, Liangyu An"""
    def reset_game():
        """Reset game status and components"""
        screen, maze, pacman, ghosts, dots, fruits, cell_width, cell_height = initialize_game(
            SCREEN_WIDTH, SCREEN_HEIGHT, GUI_HEIGHT, maze_matrix, ghost_images, fruit_images
        )
        CollisionHandler.score = 0  # Make sure the score is cleared
        return screen, maze, pacman, ghosts, dots, fruits, cell_width, cell_height

    # Initialize game components
    screen, maze, pacman, ghosts, dots, fruits, cell_width, cell_height = reset_game()

    game_buttons = GameButtons(screen, pygame.font.Font(None, 36))
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks() / 1000

    game_over = False
    fruits_generated = False
    current_direction = None
    last_move_time = 0
    move_interval = 0.15  # Adjust moving interval

    running = True
    while running:  # Main cycle
        current_time = pygame.time.get_ticks() / 1000

        for event in pygame.event.get():
            running, current_direction = handle_input_events(event, current_direction, pacman, maze, GUI_HEIGHT, game_over, game_buttons)
            if running == 'restart':  # Handling game restart
                screen, maze, pacman, ghosts, dots, fruits, cell_width, cell_height = reset_game()
                start_time = pygame.time.get_ticks() / 1000
                game_over = False
                fruits_generated = False
                current_direction = None
                last_move_time = 0
                continue
            if not running:  # User opt-out
                running = False  # Exit main loop

        if not running:  # Quit for good
            break

        if not game_over:
            if current_direction and current_time - last_move_time > move_interval:
                pacman.move(pygame.key.get_pressed(), maze, GUI_HEIGHT)
                last_move_time = current_time

            remaining_time, game_over, fruits_generated = update_game_logic(
                pacman, ghosts, dots, fruits, CollisionHandler, gameover_collision_sound,
                countdown_limit, start_time, current_time, fruits_generated
            )

        draw_game_elements(
            screen, maze, dots, fruits, ghosts, pacman, game_buttons,
            GUI_HEIGHT, CollisionHandler, remaining_time, game_over
        )
        clock.tick(60)

    pygame.mixer.music.stop()
    pygame.quit()  # Release pygame resources correctly
    sys.exit()  # Total exit

def main():
    root = tk.Tk()
    app = Start(root)
    root.mainloop()
    saber()

if __name__ == "__main__":
    main()
