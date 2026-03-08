import os
import pygame

"""Haotian Liu"""
class Screen:
    def __init__(self, width, height, title, background_image_name):
        # Set the window size
        self.width = width
        self.height = height

        # Create window
        self.surface = pygame.display.set_mode((self.width, self.height))

        # Set window title
        pygame.display.set_caption(title)

        # Dynamically construct a path to a resource file
        base_dir = os.path.dirname(os.path.abspath(__file__))  # Gets the directory of the current file
        assets_dir = os.path.join(base_dir, "..", "assets")    # Concatenate to the assets folder
        background_path = os.path.join(assets_dir, background_image_name)  # Mosaic path

        # Load background image
        self.background = pygame.image.load(background_path)

        # Resize the background image to fit the window
        self.background = pygame.transform.scale(self.background, (self.width, self.height))

    def draw_background(self, y_offset=0):
        """Draw the background picture, covering only the maze area"""
        maze_area_height = self.height - y_offset
        scaled_background = pygame.transform.scale(self.background, (self.width, maze_area_height))
        self.surface.blit(scaled_background, (0, y_offset))

    def update(self):
        """Refresh the screen"""
        pygame.display.flip()
