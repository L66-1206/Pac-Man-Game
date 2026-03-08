import os
import pygame

"""Haotian Liu"""
class PacMan:
    def __init__(self, start_x, start_y, image_name, cell_width, cell_height):
        # Initial position (calculated by matrix column)
        self.row = start_y // cell_height
        self.col = start_x // cell_width

        self.cell_width = cell_width
        self.cell_height = cell_height

        # Current direction (default left, Angle 0)
        self.current_direction = "LEFT"

        # Load the Pac-Man image
        base_dir = os.path.dirname(os.path.abspath(__file__)) 
        assets_dir = os.path.join(base_dir, "..", "assets")    
        pacman_path = os.path.join(assets_dir, image_name)   
        self.original_image = pygame.image.load(pacman_path) 
        self.original_image = pygame.transform.scale(self.original_image, (self.cell_width, self.cell_height))
        self.image = pygame.image.load(pacman_path)
        self.image = pygame.transform.scale(self.image, (self.cell_width, self.cell_height)) 

    def draw(self, surface, gui_height):
        """Draw Pac-Man on the screen"""
        x = self.col * self.cell_width
        y = self.row * self.cell_height + gui_height  # Consider GUI offsets
        surface.blit(self.image, (x, y))

    def move(self, keys, maze, gui_height):
        """Handles Pac-Man's move logic (move by cell only)"""
        new_row, new_col = self.row, self.col

        if keys[pygame.K_UP]:
            new_row -= 1  # Move up
            self.current_direction = "UP"  # Updating direction
        elif keys[pygame.K_DOWN]:
            new_row += 1 
            self.current_direction = "DOWN"
        elif keys[pygame.K_LEFT]:
            new_col -= 1 
            self.current_direction = "LEFT"
        elif keys[pygame.K_RIGHT]:
            new_col += 1 
            self.current_direction = "RIGHT"

        # Check if you are crossing the maze at the left and right exits
        if new_col < 0 and maze.matrix[self.row][0] == 0:  # The left boundary exit allows crossing
            new_col = len(maze.matrix[0]) - 1  # Reach the right border exit
        elif new_col >= len(maze.matrix[0]) and maze.matrix[self.row][-1] == 0:  # Right border exit allows crossing
            new_col = 0  # Reach the left boundary exit  

        # Check that it is within the matrix range and that there is no wall at the target location
        if 0 <= new_row < len(maze.matrix) and 0 <= new_col < len(maze.matrix[0]):
            if maze.matrix[new_row][new_col] == 0:  # Make sure the target grid is open space
                self.row, self.col = new_row, new_col

         # Rotate the picture according to the current direction
        self.rotate_image()

    def rotate_image(self):
        """Rotate the Pac-Man picture according to the current direction"""
        if self.current_direction == "UP":
            self.image = pygame.transform.rotate(self.original_image, -90)
        elif self.current_direction == "DOWN":
            self.image = pygame.transform.rotate(self.original_image, 90)
        elif self.current_direction == "LEFT":
            self.image = self.original_image 
        elif self.current_direction == "RIGHT":
            self.image = pygame.transform.rotate(self.original_image, 180)
