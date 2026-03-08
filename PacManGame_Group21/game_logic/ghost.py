import random
import os
import pygame

"""Haotian Liu"""
class Ghost:
    def __init__(self, image_name, maze_matrix, cell_width, cell_height, existing_ghosts, pacman_start_pos):
     
        """Initializes the ghost instance"""
       
        self.maze_matrix = maze_matrix
        self.cell_width = cell_width
        self.cell_height = cell_height
        self.pacman_start_pos = pacman_start_pos  # Initial location of Pac-Man

        # Randomly generate positions, ensuring that the positions are non-wall grids and do not overlap with Pac-Man
        self.row, self.col = self.get_random_valid_position(existing_ghosts)

        # Load ghost picture
        base_dir = os.path.dirname(os.path.abspath(__file__))
        assets_dir = os.path.join(base_dir, "..", "assets")
        ghost_path = os.path.join(assets_dir, image_name)
        self.image = pygame.image.load(ghost_path)
        self.image = pygame.transform.scale(self.image, (self.cell_width, self.cell_height))

    def is_far_from_existing_ghosts(self, position, existing_ghosts):
        """
        Check that the new location is at least 5 squares away from the existing ghost location in Manhattan.
        """
        for ghost in existing_ghosts:
            distance = abs(position[0] - ghost.row) + abs(position[1] - ghost.col)
            if distance < 15:  # Manhattan distance must be 15 squares or greater
                return False
        return True

    def get_random_valid_position(self, existing_ghosts):
        """
        Randomly select a valid location from the maze and make sure that the Manhattan distance from the existing ghost is greater than or equal to 5 grids.
        """
        rows = len(self.maze_matrix)
        cols = len(self.maze_matrix[0])

        # Filter all valid locations
        valid_positions = [
            (row, col)
            for row in range(rows)
            for col in range(cols)
            if self.maze_matrix[row][col] == 0  # The location is open space
            and (not existing_ghosts or self.is_far_from_existing_ghosts((row, col), existing_ghosts))  # Keep your distance from other ghosts
            and (row, col) != self.pacman_start_pos  # Does not overlap with the Pac-Man initial position
        ]

        if not valid_positions:
            raise ValueError("There is no available place to put the ghost.")

        return random.choice(valid_positions)

    def draw(self, surface, gui_height):
        
        """Draw ghosts on the screen"""
        
        x = self.col * self.cell_width
        y = self.row * self.cell_height + gui_height
        surface.blit(self.image, (x, y))
