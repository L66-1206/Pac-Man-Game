import pygame

"""Haotian Liu"""
class Dot:
    def __init__(self, maze_matrix, cell_width, cell_height, excluded_positions=None):
        """Initialize dots"""
        self.maze_matrix = maze_matrix
        self.cell_width = cell_width
        self.cell_height = cell_height
        self.excluded_positions = excluded_positions if excluded_positions else []
        self.dot_positions = self.find_dot_positions()

    def find_dot_positions(self):
 
        """Find all the locations that match the criteria and exclude the specified area"""
 
        positions = []
        rows = len(self.maze_matrix)
        cols = len(self.maze_matrix[0])

        for row in range(rows):
            for col in range(cols):
                if (
                    self.maze_matrix[row][col] == 0  
                    and (row, col) not in self.excluded_positions  # Not excluded area
                ):
                    positions.append((row, col))

        return positions

    def draw(self, surface, gui_height):

        """Draw all the dots on the screen"""

        dot_radius = min(self.cell_width, self.cell_height) // 4  # Dots size
        dot_color = (255, 255, 0)  # Dots colur

        for row, col in self.dot_positions:
            x = col * self.cell_width + self.cell_width // 2
            y = row * self.cell_height + self.cell_height // 2 + gui_height
            pygame.draw.circle(surface, dot_color, (x, y), dot_radius)

    def remove_dot(self, row, col):
 
        """Removes the dots from the specified position"""

        if (row, col) in self.dot_positions:
            self.dot_positions.remove((row, col))
