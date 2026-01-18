#full screen display one colour

import pygame
import time

# Initialize pygame
pygame.init()

# Set the screen size (full screen)
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

# Set the color (white or any other color)
color = (255, 255, 255)  # white color, you can change it to any other color

# Fill the screen with the color
screen.fill(color)
pygame.display.update()

# Wait for 10 seconds to observe the reflection
time.sleep(10)

# Quit pygame (close the screen)
pygame.quit()
