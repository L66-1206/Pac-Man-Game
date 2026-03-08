import random
import os
import pygame

"""Haotian Liu"""
class Fruit:
    def __init__(self, maze_matrix, cell_width, cell_height, excluded_positions, fruit_images):
        """Initializes the fruit instance"""
        self.maze_matrix = maze_matrix
        self.cell_width = cell_width
        self.cell_height = cell_height
        self.excluded_positions = excluded_positions
        self.fruit_images = fruit_images
        self.fruit_data = []  # Store the generated fruit data [(row, col, image), ...]
        self.active = False  # Whether the fruit has been produced

        # Load fruit picture
        base_dir = os.path.dirname(os.path.abspath(__file__))
        assets_dir = os.path.join(base_dir, "..", "assets")
        self.loaded_images = [
            pygame.image.load(os.path.join(assets_dir, img)).convert_alpha()
            for img in fruit_images
        ]

    def get_valid_positions(self):
        """Gets all available locations for generating fruit"""
        rows = len(self.maze_matrix)
        cols = len(self.maze_matrix[0])
        return [
            (row, col)
            for row in range(rows)
            for col in range(cols)
            if self.maze_matrix[row][col] == 0 and (row, col) not in self.excluded_positions
        ]

    def generate_fruits(self, dots):
        """Randomly generate fruit and remove covered beans.:param dots: Dot instance to remove covered dots"""
        if self.active:
            return  # If the fruit has grown, do not repeat

        valid_positions = self.get_valid_positions()
        if len(valid_positions) < 2:
            raise ValueError("There's not enough space to produce fruit.")

        # Choose two locations at random
        selected_positions = random.sample(valid_positions, 2)
        # 随Choose two fruit pictures
        selected_images = random.sample(self.loaded_images, 2)

        # Save fruit data
        self.fruit_data = [
            (pos[0], pos[1], img) for pos, img in zip(selected_positions, selected_images)
        ]

        # Remove beans covered with fruit
        for row, col, _ in self.fruit_data:
            dots.remove_dot(row, col)

        self.active = True  # Mark that the fruit has grown

    def draw(self, surface, gui_height):
        # Draw fruit onto the screen.
        for row, col, image in self.fruit_data:
            x = col * self.cell_width
            y = row * self.cell_height + gui_height
            scaled_image = pygame.transform.scale(image, (self.cell_width, self.cell_height))
            surface.blit(scaled_image, (x, y))
