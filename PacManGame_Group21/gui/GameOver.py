import pygame
from gui.screen import Screen

"""Liangyu An"""
class GameButtons:
    def __init__(self, Screen, font):
        self.screen = Screen
        self.font = font

        # Button size
        self.button_width = 150
        self.button_height = 50
        self.spacing = 20 

        # Rectangular area of the button (horizontally centered)
        self.exit_button_x = (575 - (2 * self.button_width + self.spacing)) // 2
        self.exit_button = pygame.Rect(self.exit_button_x, 300, self.button_width, self.button_height)

        self.retry_button_x = self.exit_button_x + self.button_width + self.spacing
        self.retry_button = pygame.Rect(self.retry_button_x, 300, self.button_width, self.button_height)

    def draw(self):
        """Draw Button"""
        # Draw button background
        pygame.draw.rect(self.screen.surface, (200, 200, 200), self.exit_button)
        pygame.draw.rect(self.screen.surface, (200, 200, 200), self.retry_button)

        # Draw button text
        exit_text = self.font.render("Exit", True, (0, 0, 0))
        retry_text = self.font.render("Restart", True, (0, 0, 0))

        # Calculate the text position (center the text inside the button)
        exit_text_x = self.exit_button.x + (self.exit_button.width - exit_text.get_width()) // 2
        exit_text_y = self.exit_button.y + (self.exit_button.height - exit_text.get_height()) // 2
        retry_text_x = self.retry_button.x + (self.retry_button.width - retry_text.get_width()) // 2
        retry_text_y = self.retry_button.y + (self.retry_button.height - retry_text.get_height()) // 2

        self.screen.surface.blit(exit_text, (exit_text_x, exit_text_y))
        self.screen.surface.blit(retry_text, (retry_text_x, retry_text_y))

    def handle_click(self, event, game_over):
        """Handle button click events"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.exit_button.collidepoint(event.pos):
                return 'exit'
            if self.retry_button.collidepoint(event.pos): 
                return 'retry'
        return None