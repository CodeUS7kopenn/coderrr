import pygame
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SPEED = 5
ASTEROID_SPEED = 5

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Set up the display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Asteroid Dodger")

# Load images
player_image = pygame.Surface((50, 50))
player_image.fill(WHITE)
asteroid_image = pygame.Surface((50, 50))
asteroid_image.fill(RED)

# Player class
class Player:
    def __init__(self):
        self.rect = player_image.get_rect(center=(WIDTH // 2, HEIGHT - 50))

    def move(self, dx):
        if 0 < self.rect.x + dx < WIDTH - self.rect.width:
            self.rect.x += dx

# Asteroid class
class Asteroid:
    def __init__(self):
        self.rect = asteroid_image.get_rect(center=(random.randint(0, WIDTH), 0))

    def fall(self):
        self.rect.y += ASTEROID_SPEED

# Game loop
def main():
    clock = pygame.time.Clock()
    player = Player()
    asteroids = []
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move(-PLAYER_SPEED)
        if keys[pygame.K_RIGHT]:
            player.move(PLAYER_SPEED)

        if random.randint(1, 20) == 1:
            asteroids.append(Asteroid())

        screen.fill(BLACK)
        screen.blit(player_image, player.rect)

        for asteroid in asteroids:
            asteroid.fall()
            screen.blit(asteroid_image, asteroid.rect)
            if asteroid.rect.y > HEIGHT:
                score += 1
                asteroids.remove(asteroid)
            if player.rect.colliderect(asteroid.rect):
                running = False

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == '__main__':
    main()