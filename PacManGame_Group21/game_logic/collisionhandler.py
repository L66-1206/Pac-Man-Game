import pygame
# Initialize the mixer
pygame.mixer.init()
# Load sound file
fruit_collision_sound = pygame.mixer.Sound("music/getscore.mp3") 

"""Haotian Liu, Liangyu An"""
class CollisionHandler:
    score = 0  # The initial score is 0
    @staticmethod
    def handle_pacman_dot_collision(pacman, dots):
        """
        Detect the collision between Pac-Man and Bean.
        If the Pac-Man is in the same position as the bean, remove the bean.
        """
        pacman_position = (pacman.row, pacman.col)
        if pacman_position in dots.dot_positions:
            dots.remove_dot(pacman.row, pacman.col)  # Bean removal
            CollisionHandler.score += 10  # Get 10 points for dots
            print("Dot eaten!")  # Print logs (optional)

    @staticmethod
    def handle_pacman_fruit_collision(pacman, fruits):
        """
        Detect collisions between Pac-Man and fruit.
        If the location of the Pac-Man is the same as the location of the fruit, remove the fruit.
        """
        pacman_position = (pacman.row, pacman.col)
        for fruit in fruits.fruit_data:
            if pacman_position == (fruit[0], fruit[1]):  # Check position
                # Play sound
                pygame.mixer.Sound.play(fruit_collision_sound)
                CollisionHandler.score += 100  # Get 100 points for fruits
                fruits.fruit_data.remove(fruit)  
                print("Fruit eaten!")  # Print logs (optional)
                break
